# Audit N4P_a (proof-level check only)

Scope: no statement was in scope for this batch (results_audited = 0). This is the
proof-level check of the ten results whose proofs changed between 2 Dec and 7 Dec
while their statements stayed. Each was diffed against the 2 Dec file
(build/before_stageE/, or build/before_stageC/ for P11_S2_d and P14_S4_e). The
changed passage was then checked against the Lean proof body, the cited Appendix A
entry and the labels it points to.

Result: all ten changed passages are correct. No file was edited, so there are no
repairs. As a sanity check all eight files were compiled with
`build_section.py --name <key>_audit4`. Each gave 0 undefined control sequences and
0 multiply defined labels; the only undefined references are to other files.

## Table

| id | first Lean root | verdict | what differed (2 Dec -> now) | what I changed |
|---|---|---|---|---|
| res:P4.S2.R02 | GlobalTheory.T.eisenstein_half_holds | proof OK | (a): the hedge "citation from memory; primary text to verify" was removed after "(res:A.5.3; Borel, Boulder, 1966)". | nothing |
| res:P4.S2.R06 | PositivityTheory.RgEis.Sp.Hd.siegelEisensteinContinuation | proof OK | First paragraph: the hedge "citations from memory; primary texts to verify" was removed after the list Langlands 1976 ... Bernstein--Lapid 2019. | nothing |
| res:P7.S5.R07.L6 | Formalism.L2.Th1.B.KNorm.two_torsion_kernel_unique_holds | proof OK | (b): "Silverman, Theorem III.2.3(d)" became "Silverman, Algorithm III.2.3(d)". | nothing |
| res:P7.S7.R39 | Formalism.A.SmithData | proof OK | Two "(ref to verify)" hedges were removed (Jacobson BA I, Sec. 3.7, Thm 3.8; Lang, Algebra, III Thm 7.8). | nothing |
| res:P9.S4.R03 | GlobalTheory.T.exists_mumfordUniformisation_unitaryTypeTrait | proof OK | Faltings--Chai pointers: "Ch. III, Sec. 4--6, Thm III.6.1" became "Sec. 4--7, Thm III.7.1"; functoriality "Sec. 6" became "Sec. 5"; Mumford equivalence "Sec. 6" became "Sec. 7"; the literal section signs became \S (ASCII). | nothing |
| res:P11.S2.R17.L4 | GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar | proof OK | Last sentence: "built from the Wach data and the Fontaine data; what remains unexplained there is recorded in ...R26.ledger" became "constructed from the Wach data and the Fontaine data in ...R26.L14--L17 (see also ...R26.ledger)". | nothing |
| res:P11.S2.R17 | GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar | proof OK | A closing parenthetical was added: parts (b) and (e) supply the trivial-bound condition of res:P11.S4.R04.L2; Local Theorems B and C (row types C/D) are stated and decomposed in res:P11.S4.R04.L4, L7, L8, L9, L10, L12--L16 and rem:P11.S4.R04.ledger. | nothing |
| res:P12.S8.R32a | UpperTheory.V.Z.Bc.indCs | proof OK | The hedge "(all external citations from memory/secondary summaries; primary texts to verify)" was narrowed to "(Arthur--Clozel Chapter 3, Theorem 6.2 to verify in primary text)". | nothing |
| res:P14.S3.R02b.L1 | Formalism.MainNotions.Ext.Lw.splitsF_g_all | proof OK | "Neukirch, ANT, I.(9.4)" became "Neukirch, ANT, Ch. I, Sec. 8--9". | nothing |
| res:P14.S4.R16.L2 | GlobalTheory.T.grid_field_has_lattices_alt | proof OK | Step 4(a): the "core clauses of R" are now pointed to res:P6.S4.R05.D2 (G1), (G2a)--(G2e) and res:P6.S6.R08.D2 (e)--(j), and the weak characterisation to res:P14.S4.D15.L1 (b). The \LeanRef core_of_weak was already there. | nothing |

No result is DEVIATION or WRONG, so there are no pasted-Lean details for such
verdicts. The details below record the evidence for each "proof OK".

## Details

**res:P4.S2.R02, res:P4.S2.R06.** Only hedges were removed.
- The Appendix A entry cited, res:A.5.3 (Siegel Eisenstein series on U(n,n): convergence, continuation, pole orders), is the right one. Its part (a) gives convergence for Re s > n/2 and part (c) gives the polynomial bound C ht(g)^M near each s_0. Applied to the K-invariant section a^{s_1+n/2} with trivial character, these give the bound in R02(a).
- The author-year list in R06 matches the sources named in the proof of res:A.5.3 (Langlands LNM 544, Shimura CBMS 93, Bernstein--Lapid). It adds Kudla--Rallis and Tan, which are standard on these poles.
- The unchanged text in the same lines also holds: delta_P^{1/2} = |det t|^{n/2} from the action Z -> t Z t^* on the hermitian unipotent radical, and convergence for Re s > n/2.
- The parenthetical "the formalization proves it directly" agrees with the Lean: GlobalTheory.T.eisenstein_series_convergent depends on GlobalTheory.CompanionTheory.GodementH.godement_sum, not on a published-result hypothesis.

**res:P7.S5.R07.L6.** Silverman, AEC III.2.3 is the "Group Law Algorithm", and its part (d) contains the duplication formula. "Algorithm" is therefore correct. The formula printed matches the Lean lemma Formalism.L2.Th1.B.KNorm.dup:
```
   209|     W.toAffine.addX x x (W.toAffine.slope x x y y)
   210|         * (4 * x ^ 3 + W.b₂ * x ^ 2 + 2 * W.b₄ * x + W.b₆)
   211|       = x ^ 4 - W.b₄ * x ^ 2 - 2 * W.b₆ * x - W.b₈ := by
```
This lemma is used in Formalism.L2.Th1.B.KNorm.dup_big through `dup_core h2 hb2 hb4 hb6 hb8 hx (dup h.1 hy)`.

**res:P7.S7.R39.** The removed hedges concern Jacobson BA I Sec. 3.7 Thm 3.8 and Lang III Thm 7.8. These are the same two references given in res:A.3.4, the right Appendix A entry (Smith normal form over a PID), and they agree with my knowledge of both books.

**res:P9.S4.R03.**
- The new main pointer, Faltings--Chai Thm III.7.1, is the one res:A.9.8 (a) itself cites ("Faltings--Chai, Ch. III Thm. 7.1"). It also matches P9_S6_c ("Ch. III, Sec. 6--7, in particular Thm 7.1 and Cor. 7.2") and P9_S4_b ("Ch. III, Sec. 5, 7").
- res:A.9.8 (a) covers a complete DVR of characteristic 0 (a Noetherian complete integrally closed local domain), so it is the right Appendix A entry.
- The Lean reaches the result by another route, through moduli spaces and res:A.9.7, as recorded in res:P9.S4.R03.rem. Citing the classical construction remains legitimate.
- The section numbers inside Faltings--Chai cannot be checked against the primary text offline. They agree with every other citation of that book in the paper.

**res:P11.S2.R17.L4.**
- All the labels pointed to exist in P11_S2_f: R26.D3 (residual realisations), R26.L14 (presented residual functor), R26.L15 (Wach-module properties in case A), R26.L16 (reduction of Wach modules), R26.L17 (existence of residual realisations attached to a top datum) and R26.ledger.
- R26.L17 constructs the realisation from L14, L15 and L16 for a point with Wach datum, Fontaine data and comparison.
- The ledger now states that this existence "formerly open at this place, is now proved in" L14--L17, so the removal of "what remains unexplained" is correct.

**res:P11.S2.R17.**
- res:P11.S4.R04.L2 (the trivial-bound condition) does use Theorem TB in both of the forms named. Its first root has the Lean statement
  `... LocalSituation.Conclusion4 D HW F → WAll D HW F → CrysOnCond D HW F → TruncatedSeriesCountingIdentities.FontaineAtPlacesOverL i → JointConditionTameBound D HW F i r π M0 h0 cB → TruncatedSeriesCountingIdentities.admTB i r π cB`
  and is proved by `GlobalTheory.TBLocal.main`. Here Conclusion4 is the conclusion of part (b), and TBLocal.main is the family form (TB1)/(TB2) of part (e), which is res:P11.S2.R17.L7.
- res:P11.S4.R04.L4 is "Local Theorems B and C", and res:P11.S4.R04.L5 (rows of type C/D) applies it in its cases (NT) and (AT). All the listed labels exist in P11_S4_b.
- Nit, no change made: the list omits res:P11.S4.R04.L18--L21 (Stage 2 of Step (II) of Local Theorem C). These are reached through rem:P11.S4.R04.ledger, which the sentence also cites, so the sentence is not wrong.

**res:P12.S8.R32a.**
- The hedge was only narrowed. The proof's first sentence, "This is res:A.12.7 (c)", is correct: res:A.12.7 (c) is exactly automorphic induction GL_2/M -> GL_4/K under these hypotheses, and its proof cites Arthur--Clozel Ch. 3 Thm 6.2.
- The Henniart--Herb (Duke 78, 1995, 131--192) and Henniart (Bull. SMF 140, 2012) references are correct as far as I know.
- In the Lean the root is a theorem: `theorem indCs : Z.InvariantSubmoduleMonicPolynomial.E.IndCs := Z.InvariantSubmoduleMonicPolynomial.E.indCs_of_bcfl PositivityTheory.Rg.Tf.Loc.bcflUnit`. So the formalization derives it from a base-change fundamental lemma, and citing the classical result stays legitimate under rule (b).

**res:P14.S3.R02b.L1.** Neukirch, ANT, Ch. I, Sec. 8 (extensions of Dedekind domains, the fundamental identity) and Sec. 9 (Hilbert ramification theory: in a Galois extension all the e and f are equal and efr = n) cover the two facts used. The broader pointer is correct.

**res:P14.S4.R16.L2.** The six core clauses are exactly the Lean structure GlobalTheory.Hk3.Core:
```
    89| structure Core (R : RealDat D A Ks) (F : Face D A) : Prop where
    90|   lev : R.toLevCh.Is A.μ0
    91|   grp : R.IsGrp F
    92|   fam : R.IsFam
    93|   models : R.IsModels
    94|   chain : R.IsChain
    95|   thP : R.IsThP
```
- res:P6.S6.R08.D2 items (e)--(j) are Core laws 1--6: level-character, group, family, model, chain and theta-pair.
- res:P6.S4.R05.D2 (G1), (G2a)--(G2e) are the level-and-twist laws and the five core law groups: group, family, model (21 clauses), chain (11 clauses) and theta-pair (7 clauses).
- GlobalTheory.CoreOfWeak.core_of_weak derives Core from `R.WeakCharacterisation F → R.toRealDat.ExAt → Core R.toRealDat F.lv2 ∧ ...`. The weak characterisation of a three-level real link is res:P14.S4.D15.L1 (b).
- All the new labels exist.

## Remarks outside the scope

- P14_S4_e, line 297: the pointer paragraph after res:P14.S4.O00b also changed since 2 Dec. It is not in this batch and was not audited. It compiles without undefined control sequences.
- Non-ASCII bytes are still present, outside the results in scope and already there on 2 Dec. In P7_S5_a, line 483 has "Vélu" (lemma title). In P9_S4_a, line 156 has "étale" (proof of res:P9.S4.R04). They were left untouched.
- The P9_S4_a build prints "ERROR: ! | [] | [7] | Underfull ...". This is the log display of an overfull box at lines 121--122 (in res:P9.S4.R04), not a TeX error. The PDF builds and the counts are clean.
- The hedge removals rest on my knowledge of the references and on agreement with the Appendix A entries. No primary text could be consulted offline.
