# Closure report: P7_S7_d (closing editor, job P7_S7_d, 2026-11-30)

Ledger remarks before: 1 (`rem:P7S7R21-ledger`). After: 0. The blocker of the review (finding 1: the proof of
`res:P7.S7.R21.L17`, the four level bounds, was missing) is repaired: L17 is now proved in the text, from six new
results `res:P7.S7.R21.L19` to `res:P7.S7.R21.L24` and from `res:P7.S7.R38` (MV7, file P7_S7_b).
Build `P7_S7_d_close`: OK, 37 pages (23 before), 0 undefined control sequences, 0 multiply defined labels; the 21
undefined references are to labels of other files, all present in the label index.
Evidence levels (PROOF-READ / STATEMENT-READ / not read) are itemised in the section "CLOSURE" of
`paper/tex/sections/P7_S7_d.evidence.md`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P7S7R21-ledger | (a) (LB3): reduction of the third level bound to the mean-value theorem MV7 (fibres of cbox(delta), the MV7 instance attached to a fibre, its hypotheses, the bound of its error terms by (30+C_M)/Y) | (4) | written: proof of `res:P7.S7.R21.L17`, part (LB3); three routine pointers (`restTMSize_proved`, `restTMHyp_of`, `restTMEps_proved`) |
| rem:P7S7R21-ledger | (a) MV7 itself, as input | (1) | cited at the place of use: `res:P7.S7.R38` (printed statement read; hypotheses (a) to (e) checked against the instance); see REQUESTS TO OTHER FILES for its status |
| rem:P7S7R21-ledger | (b) (LB1): good sublattice of the block lattice from dual families in the level lattices (harmonic lifts, orthogonality and Gram formula of the levels, lattice comparison with loss p^eta, valuation bound, base change between Z_p and O) | (4) | written: `res:P7.S7.R21.L19`, `.L20`, `.L21` (a), (b), (d), (e), `.L22`, `.L23` (a); proof of L17, part (LB1) |
| rem:P7S7R21-ledger | (c) (LB2): mean over the last input of the bad counts of a level form (orthogonal bases over Z_p, window mean for the last tie) | (4) | written: `res:P7.S7.R21.L23` (b), `.L24`; proof of L17, part (LB2) |
| rem:P7S7R21-ledger | (d) (LB4): sum of the ranks of the level lattices at most the block rank (independence of the levels) | (4) | written: `res:P7.S7.R21.L21` (c), `.L22` (c); proof of L17, part (LB4) |
| rem:P7S7R21-ledger | (e) the intermediate predicates of the formal chain (rank comparison under base change, orthogonal lattices, window bound, independence over Q_p) and the chain of reductions producing them | (4) | written as mathematics in `res:P7.S7.R21.L21` to `.L24`; the chain itself is bookkeeping of thresholds and is summarised in the remark `rem:P7S7R21-ledger` (now titled "On the proof of the level bounds") |
| rem:P7S7R21-ledger | (e) Smith normal form over Z_p | (2) | cited at the place of use (proof of L24 (a)) through the paper's statement `res:P7.S7.R39` (ii); no Appendix A entry needed |
| rem:P7S7R21-ledger | (e) valuation-window lemma and the count of bad invariant factors through a Smith decomposition | (1) | cited at the place of use (proof of L24 (a)): `res:P7.S7.R38.L7`, `res:P7.S7.R38.R1` (2) |

## CHANGED OR ADDED RESULTS

- res:P7.S7.R21.L19: added (definition): ties of a block, harmonic lifts, the maps Theta_l, the Z_p-forms SSZ_{Z_p}, the level forms, the constants lc_l, df_l, the sizes a^sharp, lambda^sharp, eta, x^sharp, the embedding iota_p of Q_p in K.
- res:P7.S7.R21.L20: added (lemma): one tie; expansion of the harmonic lift, its annihilation by the augmented lowering operator, Gram formula and orthogonality of the raised lifts.
- res:P7.S7.R21.L21: added (lemma): the levels of a block; sizes, orthogonality and Gram formula, independence, comparison p^eta Theta_l(u) in SSZ_{Z_p}, valuation inequality against lambda_pass.
- res:P7.S7.R21.L22: added (lemma): base change between Z_p and O; spans of highest-weight spaces, rank of the block lattice, compatibility of iota_p with SSZ and the Fock form.
- res:P7.S7.R21.L23: added (lemma): (a) dual families give a good sublattice; (b) orthogonal families for symmetric forms over Z_p, p odd, with the count n_1 <= rk L <= n_1 + bad. (b) is stated for a general Q_p-vector space (more general than the Lean statement, which is for the level lattices).
- res:P7.S7.R21.L24: added (lemma): window mean for the last tie; (a) general bound (the Lean statement `winLvl` at the size parameter A = a^sharp), (b) the bound 5/Y under (HI).
- res:P7.S7.R21.L17: statement NOT changed; proof added (it had none); `\Lean` line extended, earlier names kept.
- (unnumbered) rem:P7S7R21-ledger: changed: retitled "On the proof of the level bounds", now records that the proof uses (HI) only, the thresholds 1, 1, 2, the role of C_M = 1, and where `res:P7.S7.R38`, `.R38.L7`, `.R38.R1`, `res:P7.S7.R39` enter.
- (unnumbered) rem:P7S7R21-used-clauses, rem:P7S7R21-constants: changed: sentences that leaned on the Ledger rewritten.
- (unnumbered) introduction of the file: the pointer to the Ledger replaced by the plan of the proof of L17; one sentence on local letters added to the conventions paragraph.

First Lean roots of the added statements, for the auditor: L19 `Formalism.GM.M.tieP` (objects; see the `\Lean` line for
each object); L20 `Formalism.GM.FockB.step_same`, `step_orth`, `Formalism.GM.ProjS.fh_P`,
`Formalism.InvariantFactorPaths.KP.LL.harmonicProjection_expand` (the text states them for one tie over a field of
characteristic 0); L21 `Formalism.MainNotions.G.SymmetricFormBlocks.gB_deg_le` (a), `Th_orth`, `Th_fock` (b),
`Formalism.GM.M.ss_direct` (c), `restLL_proved` (d), `restVal_of_num` with `restValNum_proved` (e); L22
`restYbc_of_funY` (a), `restBCdim_of` (b), `restDimBC_proved` (c); L23 `goodSub_of_dual` (a), `OrthLat` with
`orthCount_of` (b); L24 `Formalism.MainNotions.G.GramWindowAlt.winLvl` (a), `restWinE_proved` (b).

## STILL OPEN

None in this file.

## APPENDIX A REQUESTS

None. The two facts on p-adic valuations of factorials used in the new proofs (consequences of Legendre's formula)
are proved in the text before `res:P7.S7.R21.L19`; the Smith normal form is cited through `res:P7.S7.R39`.

## REQUESTS TO OTHER FILES

- P7_S7_b, `res:P7.S7.R38` (MV7): no change requested. For the chief editor: when this report was written, P7_S7_b
  still carried the remark `res:P7.S7.R38.Ledger` (open entries on `res:P7.S7.R38.L9`, `.L10`, `.L12`, `.L13`).
  `res:P7.S7.R21.L17` (LB3), and through it `res:P7.S7.R21`, use `res:P7.S7.R38` as a cited theorem; the status of
  Local Theorem A in the finished paper is therefore that of `res:P7.S7.R38`.
- P7_S7_b: keep the labels `res:P7.S7.R38`, `res:P7.S7.R38.D1`, `res:P7.S7.R38.L7`, `res:P7.S7.R38.R1`, the item
  number "(2)" of the remark `res:P7.S7.R38.R1`, the lettering (a) to (e) of the hypotheses of `res:P7.S7.R38`, and
  the names of the quantities of `res:P7.S7.R38.L7` (nu, delta_0, y_0, d, Y_0, E, Xi) and of `res:P7.S7.R38`
  (r, a, E, Y_lambda, d_lambda, n^0_lambda, S_lambda, kappa, D, theta_lambda). They are quoted in the proofs of
  `res:P7.S7.R21.L24` (a) and of `res:P7.S7.R21.L17` (LB3). If any of them changes, those two places must follow.
- P7_S7_c: keep the item number "(ii)" of `res:P7.S7.R39` (Smith decomposition over Z_p), quoted in the proof of
  `res:P7.S7.R21.L24` (a).

## EDITORS' ITEMS

- Evidence file, section 6 ("proposed further lemma list for the editors, rule W9": the components of the proof of
  L17 with their Lean entry points): applied. The components are now `res:P7.S7.R21.L19` to `.L24` and the four
  parts of the proof of L17; they are organised by mathematical content, not by Lean predicate.
- Evidence file, REVIEW RESPONSES 13 / review finding 13 (W6: letters with a fixed meaning elsewhere in the paper
  are reused locally: block b, epsilon, x, xi, u, j, q, t_seg, o, f, d'; proposal: sans-serif local letters as in
  P7_S7_b): applied in part. A sentence in the conventions paragraph at the head of the file now states that these
  letters carry, up to the end of the proof of `res:P7.S7.R21`, the local meanings fixed in L1 to L5. The wholesale
  renaming is dismissed: it would touch almost every statement of the file (all audited EXACT in
  `reviews/audit_P7_e.md`), is a redraft and not a closing edit, and would have to be decided together with the
  sibling files that use the same objects. The new text follows the conventions of the file (instance X and
  variables X_{lambda,c}, block b, parameter a); its own auxiliary letters were chosen not to collide with them
  (basis indices a', a''; eigenvalues n_w, n_e; second bidegree (o_2, n_2); a basis omega_i in the proof of L22).
- Evidence file, section 7 ("Notation proposals for the editors (W6)": list of the local symbols introduced in L1
  to L5 and L12, none a macro): dismissed. It asks for a decision on macros.tex, which this pass may not edit; the
  printed text uses these symbols consistently and needs no change.
- Evidence file, REVIEW RESPONSES 1 (blocker, L17 not proved): applied, see ITEMS.
