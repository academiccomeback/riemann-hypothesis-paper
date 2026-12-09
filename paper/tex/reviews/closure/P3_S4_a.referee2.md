# Referee 2 report: P3_S4_a (Pass-2 closure, checked 2 Dec 2026)

File: `paper/tex/sections/P3_S4_a.tex`. Result changed by the Pass-2 editor: `res:P3.S4.R01e` (definition, item (X6)); remark `res:P3.S4.R01e.ledger` converted from "Ledger" to "Completeness of the records". No proof was added or rewritten by the pass; every ITEMS row of the editor's report is kind (3) ("unfolded completely"), so the review is a statement audit of (X6) against the Lean records `NAut`, `NBC`, `NTypes`, `NTh`, `LocBridge`, `N.LocTie`, `N.BcTie`, `N.RbarTie`, and, because the remark claims that the whole point is now stated, `NTw`, `NExp` and the relations used by (Z), (Zg), (Par).

Build after repair: `P3_S4_a_ref2` OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all `\cref` targets resolve here or in `label_index.tsv`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P3.S4.R01e | `Formalism.BasicNotions.LocTheory` (exists; DataNLoc.lean 564) | WRONG | (X6)(ii): composite condition "agrees with sigma_0 o emb_i on LL" ill-formed (`NAut.iota_LL`); letter Pi used for the set of types, the member component Pi_u and the automorphic parameters; axiom L + 0_v = L (`lpSum_zero`) missing; `inePol` domain given as I_v (Lean: G_E, with `inePol_sum` on G_E); "twisting preserves conjugate self-duality" stronger than `csd_tw`; v = v' case of `plGw_nconj` dropped. (X6)(iv): `NTypes` fields `Mray*`, `g_Mray`, `g_cond`, `BB_disj`, `tg*`, `heckeLoc_gamma_places`, `iota*`, `teichC*`, `inertiaCharpoly_type`, `chiT_tg`, `locPar_dim`, `AmbPar` stated nowhere. (X6)(i): `NTw` fields `cc_cm`, `delta_open`, `delta_tame`, `hk`, `ThetaPsi`, `lamG*`, `Xv_def`, `qs*`, `twOf`, `twSide`, `twist₂`, `twO_emb`, `psiL*`, `chi_tw` and `NExp` fields `twPsi`, `twDel`, `delU_res`, `delU_conj`, `embB`, `eH` stated nowhere; cited (a) of `res:P11.S4.R10.L1` claims O_iota finite over O^0_iota (not in the Lean, and impossible). (X6)(v): `thV`, `datPhi` on Hom(Lt, K) instead of all maps Lt -> K; undefined symbol hk^{(y)}_P; action direction of K_q unstated. (X6)(vii): "potentially crystalline for the bridge" undefined (`res:P0.S1.R09.D3` has no such notion); jump clauses stated without the de Rham hypothesis of `LocTie`; L-valued representations with L' = L_{i,v} omitted; the relation "base change" on which (Z), (Zg), (Par) rest (`N.IsBCV`) defined nowhere in the paper. | (ii) clauses rewritten from `iota_LL`, `iotaQ_alg`, `lpSum_zero`, `inePol_sum`, `csd_tw`, `plGw_nconj`; elements of A_i, AU_j renamed Psi; (iv), (i) missing fields added; (i) corrects the finiteness claim of the cited definition; (v) domain, semilinearity, action direction and notation T^{(y)}_P corrected; (vii) local tie rewritten exactly (model of the bridge, dimension conditions, potentially crystalline via a finite F' containing F_v, jumps and multiplicities under the de Rham condition, both coefficient cases); residual tie hypothesis made explicit; base change defined from `IsBCV`/`isoLoc`/`isoInf`/`ubc` and (Z), (Zg), (Par) restated from `ZN`, `ZgoodN`, `HasParamX`, `goodSig`, `MtParTie`. Label, origin mark kept; `\Lean` line extended by `N.IsBCV`, `N.ZN`, `N.ZgoodN`, `N.HasParamX`, `N.MtParTie`, `LocBridge.IsCrysW`, `IsdRW`, `IsPotCrysW`, `IsJumpW`, `multW`. |

Checked and correct as printed: (iii) `NBC` (apart from the letter; n_V/2 is exact since k, m are even and t odd, `Ranks`); (iv) `bc`, `rbar` and the two compatibilities; (v) all other `NTh` fields; (vi) `LocBridge` with `nbr_ind`, `self_good`, `ntwbr`, `ntwbr_ind`; (vii) `BcTie`; the conclusion of `RbarTie`.

## PROOF REVIEW

No proof in this file was added or rewritten by the pass; the five ITEMS rows are definitional unfoldings (kind (3)), reviewed above as statements. Findings by severity (before repair):

1. res:P3.S4.R01e.ledger / (X6), **blocker**: the remark declared every record complete, but the type record (19 `NTypes` fields), the twisting and exponent records (about 40 `NTw`/`NExp` fields) and the base-change relation of (Z), (Zg), (Par) (`N.IsBCV`, 8 lines) were stated nowhere: `res:P11.S5.R07.D1` (b), (c) and `res:P11.S4.R10.L1` (a)-(e) do not contain them (read in full). A false "complete". Fix: all added to (X6) from the Lean; remark text corrected.
2. res:P3.S4.R01e (X6)(ii), **blocker**: ill-formed clause "whose composite agrees with sigma_0 o emb_i on LL" (Lean `NAut.iota_LL`: iotaQC (iotaQ (embK i x)) = embLL x, `Rows.Data.embLL` = sigma_0). Fix: rewritten.
3. (X6), **major**: Pi with three meanings in one statement. Fix: Psi for automorphic parameters.
4. (X6)(vii) local tie, **major**: undefined "potentially crystalline" for the bridge; jump clauses without the de Rham hypothesis (`LocTie`, lines 1392-1397, 1410-1415); case of L-valued rho with L' = L_{i,v} omitted (`LL'` ranges over all finite extensions with `nbr.LL ≤ LL'`). Fix: rewritten from `LocBridge.rep/repE`, `IsCrysW`, `IsdRW`, `IsPotCrysW`, `IsJumpW`, `multW`, `IsCrys`, `IsJumpV`, `multV`.
5. (X6)(ii), **major**: `csd_tw` misstated (stronger); `lpSum_zero` missing. Fix: corrected and added.
6. (X6)(v), **major**: Hom(Lt, K) in place of all maps (`NTh.thV`, `datPhi`). Fix: corrected.
7. (X6)(i), **major**: the cited `res:P11.S4.R10.L1` (a) says O_iota is finite over O^0_iota; `NTw` has only `O_inj`, and finiteness is impossible (`resO_ac` vs O^0 finite over Z_l). Fix: correction stated in (X6)(i); request filed.
8. minors: `inePol` domain; undefined hk^{(y)}_P (now T^{(y)}_P of `res:P11.S4.R10.L1` (e), `NExp.hkF`); action direction of K_q (`actK_mul`); semilinearity of ev (`ev_smul`); Frobenius "at A_v" vs every place above v (`wdOf_frob`, `chi_mu`, `IsRepOfSig`); v = v' case of `plGw_nconj`; residual tie "as in the base-change tie" ambiguous.

No `\LeanRef` pointer was added by the pass or by the referee.

## LEDGER REMARKS

None remain in the file. The remark `res:P3.S4.R01e.ledger` keeps its label (cited by other files) and the title "Completeness of the records"; after the repair it is true: every data and condition of the D7 fields `nd`, `ntw`, `naut`, `nbc`, `nexp`, `ntypes`, `nth`, `nbr`, `ntwbr`, the four ties and `Z_tie`, `Zgood_tie` is now on the page, either in the cited definitions or in (X6) itself. (The (X6) items other than those listed were checked field by field; the referee did not re-audit (X1)-(X5), (X7)-(X9), which this pass did not touch.)

## CHANGED BY THE REFEREE

res:P3.S4.R01e

(Text of the remark `res:P3.S4.R01e.ledger` also amended; it is a remark, not a result.)

## REQUESTS TO OTHER FILES

- `P11_S4_a.tex`, `res:P11.S4.R10.L1` (a): "complete discrete valuation rings O^0_iota ⊆ O_iota ⊆ O_{iota,c}, each injective and finite over the previous one" is wrong for O_iota over O^0_iota (Lean `NTw` has only `O_inj` and `O_l`; O_iota has algebraically closed residue field, so it cannot be finite over O^0_iota); (b) the character varkappa_iota has open kernel (`delta_open`), not merely continuous. The fields of `NTw`/`NExp` missing from (a)-(e) are now listed in `res:P3.S4.R01e` (X6)(i); (a)-(e) may cite that item instead of being extended.
- `P11_S5_c.tex`, `res:P11.S5.R07.D1` (c): the relation "P is a base change of Pi" is used but never defined; it is now defined in `res:P3.S4.R01e` (X6)(vii) (from `N.IsBCV`): cite it. The lemma `res:P11.S5.R07.L2` says "the defining conditions of a base change only involve the multiset of its parts"; this is true of that definition. (b) omits `locPar_dim`, `AmbPar` and the other `NTypes` fields now in (X6)(iv).
- `P11_S1.tex` (proof of `res:P11.S1.R12.L1`, paragraph "The automorphic record", line 389), `P14_S2_e.tex`, `P14_S2_i.tex`, `P16_S15.tex` / Appendix D: as already requested by the Pass-2 report, drop the statement that the records of (X6) "are not unfolded there" and the Ledger rows for `res:P3.S4.R01e.ledger`.
- Carried forward from the Pass-2 report: `P7_S1.tex`, `res:P7.S1.R03` (8) points to `res:P7.S7.R13a.L1` for M_G; M_G is defined before `res:P7.S7.R13d.L1`.
