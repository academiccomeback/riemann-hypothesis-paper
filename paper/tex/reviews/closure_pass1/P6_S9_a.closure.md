# Closure report: P6_S9_a (closing editor, job P6_S9_a, 2026-11-30)

Ledger remarks before: 1 (`res:P6.S9.R01.ledger`). After: 1 (the same label, rewritten: only (I2), (V) and (I4deg) remain).
Build `P6_S9_a_close`: OK, 16 pages (was 11), 0 undefined control sequences, 27 undefined references (all to labels of
other files present in label_index.tsv), 4 overfull boxes > 10pt (pre-existing long `\Lean` lines).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S9.R01.ledger | (I1) the test vector F lies in T_P (`GlobalTheory.NormSum.RepInv.test_mem`) | (4) real argument | Written as new lemma `res:P6.S9.R01.L5`: F = sum r_l W_{z_l} e0, (V1), integrality (Lat) of Im H and q on La_0, commutation rule (CR); invariance under Q La_0. |
| res:P6.S9.R01.ledger | (I2) rational equivariance (`GlobalTheory.OddRank.exact_equivariance` = `oddEq_of_mem`, 116 dominated declarations) | (5) still open | Kept in the rewritten Ledger, with the structure of the Lean proof as read from its top level (theta_span, om_eq_pull_of_vacuum, factor, row/col) and the axioms it uses (inert/split axioms of `WeilO`, not defined in the paper). |
| res:P6.S9.R01.ledger | (I3) expansion of omega(g,h)F at p (`GlobalTheory.NormSum.kernel_eq_sum_translates`) | (4) real argument, residual (5) | Written as new lemma `res:P6.S9.R01.L7` (four steps: lifting axiom (W3) + approximation, vacuum statement (V), lattices at p, calculus of combinations of translates, local form (V2)). Residual: statement (V) (`GlobalTheory.NormSum.vacuum_under_adelic_pair`), kept in the Ledger. |
| res:P6.S9.R01.ledger | (I4) jets of U_s Theta_beta (`GlobalTheory.ProductJets.jets_translate_product`) | (4) real argument, residual (5) | Written as new lemma `res:P6.S9.R01.L6` (coordinates in the basis beta, product formula, Leibniz rule). Residual: the one-variable bound (I4deg) (`GlobalTheory.TorsionJets.jet_translate_le`, about 470 declarations with the p-adic fields of the CM-theta inputs), kept in the Ledger. |
| res:P6.S9.R01.ledger | statement on `GlobalTheory.NormSum.inp_all` (746 dominated declarations) and "later results use the inputs through this entry" | rewritten | The Ledger now states which fields this section uses; the sentence about later results is replaced by a request to P13_S5_c (below). |

## CHANGED OR ADDED RESULTS

- res:P6.S9.R01.L5 -- added: the test vector F is holomorphic and invariant under ph(x)U_x for x in Q La_0, hence in T_P (Lean `GlobalTheory.NormSum.RepInv.test_mem`; the printed m = Q is the one of the Lean proof).
- res:P6.S9.R01.L6 -- added: statement (I4), jets of U_s Theta_beta at 0 in B_p(p^{k v_p(N_0)+k[p=d]/4}) (Lean `GlobalTheory.ProductJets.jets_translate_product`); proof uses (I4deg).
- res:P6.S9.R01.L7 -- added: statement (I3), expansion of omega(g,h)F at p as a combination of translates of Theta_beta (Lean `GlobalTheory.NormSum.kernel_eq_sum_translates`); proof uses (V).
- res:P6.S9.R01.ledger -- changed (remark; no statement): rewritten to list only (I2), (V), (I4deg).
- (unlabelled, Notation of the section) -- added for the auditor: definitions q, ph, al, pt, W_z, La(L,L'), L_g, I_{A1,A2}; (CR); (Lat); axioms (V1) (Lean: first conjunct of field `vac`, `oddE0`), (V2) (Lean `LocForm`), (W3) (Lean field `lift` of `WeilO`, with `CloseTo`, `IhE`); the open statements (V) (Lean `GlobalTheory.T.vacuum_under_adelic_pair_modulus_one`) and (I4deg) (Lean `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`). The statements (I1)-(I4) themselves are unchanged.

## STILL OPEN

- res:P6.S9.R01.ledger; (I2): rational equivariance of the Weil operators of a definite theta pair on T_P; Lean entry points `GlobalTheory.OddRank.exact_equivariance` = `GlobalTheory.OddRank.oddEq_of_mem` (dominated subtree 116 declarations; `GlobalTheory.OddRank.row`, `col` about 50 lines each, `GlobalTheory.ThetaSpan.theta_span`, `GlobalTheory.NormSum.RatExtend.om_eq_pull_of_vacuum`); needs the inert/split axioms of `Formalism.MainNotions.StandardLatticesGL3.WeilO` to be introduced in the paper.
- res:P6.S9.R01.ledger; (V): the Weil operators map the vacuum to a unimodular algebraic multiple of the intertwined vacuum, with p-adic unit constant at elements trivial at p; Lean `GlobalTheory.NormSum.vacuum_under_adelic_pair` (51 lines), `GlobalTheory.NormSum.VacMove.exists_scalar` (90 lines), field `odd4` = `GlobalTheory.VacuumScalar.vacuum_scalar` (dom 5, file of about 650 lines).
- res:P6.S9.R01.ledger; (I4deg): p-adic bound for the jets of one-variable torsion translates of theta_{Lambda,t0}; Lean `GlobalTheory.TorsionJets.jet_translate_le` (dom 109) with the fields model/jets/transl/two/split/use1 of the CM-theta inputs (`GlobalTheory.UnitModel.modelEx_holds` 81, `GlobalTheory.ThetaJets.jetsPh_all` 139, `GlobalTheory.ThetaTransl.transl_holds` 100, `GlobalTheory.EvenTheta.atTwo` 21, `GlobalTheory.ThetaSplit.splitZero` 13; about 470 declarations in all). Part VII (`res:P7.S5.R05.L13`) proves related one-variable statements for its own p-adic models; a comparison could close part of it (p not dividing N_0), not the split case p | N_0.
- (not a Ledger remark) res:P6.S9.R02.rem: the archimedean companion ArchSt is stated without proof (Lean `GlobalTheory.ArchNorm.norm_meanInf_posLog_le`, 118 lines, with `PositiveMeans.means_le`, Chowla-Selberg input); unchanged, as before (review finding M2).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P6_S7_a.tex, (N5) (definite theta pairs): the definition lists "a vacuum vector e_0 and Weil operators ... with characters and signs" only. The formalization's pairs also carry: (V1) e_0 holomorphic and al(x)U_x e_0 = e_0 on La_0; (V2) the local form of e_0 at every p (`LocForm`); and the axioms of `WeilO` (maps/add/smul/one/mul, lift, inert, split). P6_S9_a states (V1), (V2) and the lifting axiom (W3) and uses them; (N5) should list them (or refer to P6_S9_a's Notation). Also: the Heisenberg translate W_z of (N5) includes the phase ph(pt(z)) = exp(pi i q(pt z)) (Lean `Wd` = `wdPh` * `U`).
- P13_S5_c.tex, lines 106, 110, 128 and 343: "the CM-theta inputs (which hold at every point, \cref{res:P6.S9.R01})" / "the CM-theta inputs are \cref{res:P6.S9.R01}": res:P6.S9.R01 does not prove the CM-theta inputs (the 22 fields of `GlobalTheory.NormSum.Inp`); the formalization proves them (`GlobalTheory.NormSum.inp_all`), and the paper reproduces only the parts used in P6_S9_a, with (I2), (V), (I4deg) open in `res:P6.S9.R01.ledger`. The citation should be to `res:P6.S9.R01.ledger` (or a Ledger of P13_S5_c) with that wording.
- P16_S13_a.tex (Appendix D), rows for res:P6.S9.R01 (lines 1087-1091): the ledgered content of res:P6.S9.R01.ledger is now (I2), (V), (I4deg) only; (I1), (I3) (modulo (V)) and (I4) (modulo (I4deg)) are proved in `res:P6.S9.R01.L5`, `L7`, `L6`.

## EDITORS' ITEMS

- "P13_S5_c.tex line 341 cites 'the second half of res:P6.S9.R02', should be res:P6.S9.R02.rem" -- dismissed for this file: already applied in P13_S5_c (it now cites `res:P6.S9.R02.rem`).
- "P13_S5_c.tex cites res:P6.S9.R01 for the inputs; the blueprint must assign these subtrees to units" -- blueprint part dismissed (blueprint-only); the citation part turned into a request to P13_S5_c (above).
- "Extra numbered items written by this chunk" (informational list) -- dismissed (no action on the printed text); the new lemmas L5-L7 are listed above.
