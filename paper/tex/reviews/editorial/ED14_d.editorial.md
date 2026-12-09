# ED14_d editorial pass (2 Dec 2026): P14_S2_l, P14_S2_m, P14_S2_n, P14_S2_o, P14_S3_a, P14_S3_b, P14_S4_a, P14_S4_b, P14_S4_c

Files edited: `P14_S2_l` (CRLF), `P14_S2_m` (CRLF), `P14_S2_n` (LF), `P14_S3_a` (LF), `P14_S3_b` (LF), `P14_S4_a` (CRLF), `P14_S4_b` (CRLF) and `P14_S4_c` (CRLF). Line ends are kept; this was checked by byte count after the edits. `P14_S2_o` is unchanged: its requests were already met or were not for this file.
Evidence was appended to the eight `.evidence.md` files of the edited section files, under the heading "EDITORIAL, 2 DEC 2026".
Builds (`<key>_ed2`): every edited file builds OK with 0 undefined control sequences and 0 multiply defined labels. Pages: l 27, m 24, n 32, S3_a 29, S3_b 12, S4_a 23, S4_b 40, S4_c 50. A script checked that every `\cref` target in the nine files exists in some section file.
Scratch: `paper/tex/build/scratch_ed2_ED14_d/` (helper scripts and the scripted R14d.L3 edit).

## APPENDIX A CITATIONS

**P14_S2_l, P14_S2_o, P14_S3_a, P14_S3_b, P14_S4_a, P14_S4_b, P14_S4_c.** List A is empty.

**P14_S2_m.** Both entries are used in the proof of `res:P14.S2.R31l.L4`. Both are cited.
- `res:A.7.9` (local Gelfand–Kazhdan): **cited** in clause (iii). Here sigma is the local component at a finite place w' of the unitary cuspidal automorphic representation tilde-pi. So it is an irreducible admissible representation of GL_r(E_{w'}), and E_{w'} is non-archimedean. This matches the entry and the Lean `GelfandKazhdan.equiv_contra`, which needs IsNonarchimedeanLocalField, IsAdmissible and IsIrreducible. The name "theorem of Gelfand and Kazhdan" is kept. The 1975 reference is dropped. The `\LeanRef` is kept.
- `res:A.4.31` (Hecke characters trivial at the primes of degree one): **cited** in clause (iv), in its CM form, for the character chi' chi_pi^{-1}. That character is unramified with value 1 at almost all places of E split over E^+. The Lean `HeckeSplitRow.eq_one_of_split` has exactly that hypothesis. The Neukirch reference is dropped.

**P14_S2_n.** Both entries are cited.
- `res:A.1.14` (bounded sesquilinear forms): **cited**, part (b), at `res:P14.S2.R31m.L3` (I3) for the good operator G with <x,Gy> = ∫ e_X(g) <x,R(1,g)y> dμ_f(g). Here e_X is integrable, the R(1,g) are contractions and their matrix coefficients are measurable. The inner product is conjugate-linear in the first variable, as in the entry. The Reed–Simon reference is dropped.
- `res:A.6.12` (Haar measure, modular function, unimodularity): **cited** at `res:P14.S2.R31m.L3` (I2), "Scale tie":
  - Part (a) is cited for "transport and uniqueness of Haar measure up to a positive factor". The Folland reference is dropped.
  - Part (b) is cited for the unimodularity of U(P',Q') = U(J), where J = diag(±1) is hermitian and invertible. The text said "|det Ad(g)|^{±1}, the sign depending on the convention". It now reads |det Ad(g)|^{-1}, the convention of the entry. The invariance under Ad(u) is invariance under conjugation, which is in the entry's conclusion.
  - Also **cited**, part (a), in the proof of `res:P14.S2.R31m.L11` (a), "Haar measure transfer along the Borel isomorphism ι_X". I read the Lean `EvalNormTransfer.exists_map_eq_smul`: ι_X is continuous with continuous inverse, and the constant is `haarScalarFactor`, so this is transport plus uniqueness. This place was not named in the brief.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S2_l | P13_S2_b (pass 1) | define the column datum (block data of the row-side family) | not for this file | Belongs with `res:P14.S2.R30ba` in P14_S2_i. ED14_c recorded it there as "needs a writer". |
| P14_S2_l | P14_S2_h (pass 1) | F3, F4, (3) of the R31i ledger now written in R30.L2 (S1) and R30.L3 (d); (f) is R06 | already satisfied | The Ledger was removed in Pass 2. F3 is cited to R31g (b), F4 and (3) are argued in this file, and (f) cites R06. |
| P14_S2_l | P14_S2_h (pass 1) | seed definition of R31i.L4: no change needed | already satisfied | |
| P14_S2_l | P14_S2_k (pass 1) | the Green part of F2 is `exists_nStage_grpTrue` = R31d.L4; may cite it | applied | The proof of R31i.L5 (a) now cites `res:P14.S2.R31d.L4` next to `res:A.7.3`, as P14_S2_h (S1) (iv) does. |
| P14_S2_l | P14_S2_c (pass 2) | R03.L6, R03.L5 and `StepZero.law0` (proof of R03.L1) are proved and can be cited | applied | In the proof of R31i.L5 (b), the law at level zero now points to Step (P5) of the proof of `res:P14.S2.R03.L1`. R03.L5 and R03.L6 are not used in this file. The sentence on the "two unopened chart-index and law" checks agrees with `rem:P14.S2.R03.L1.ledger` (a), (b) as it stands. |
| P14_S2_l | P14_S2_f (pass 2) | (2)(h) results now proved in R09.L2 (a) | already satisfied | (h) cites `res:P14.S2.R09.L11`. The Ledger is gone. |
| P14_S2_l | P14_S2_h (pass 2) | S0–S5 and `extend_pinned` are written in R30.L2 and R30.L5 | applied | The proof of R31i.L5 (b) now opens with "This is `res:P14.S2.R30.L5`" (same Lean root). The argument is kept: it duplicates R30.L5, see below. |
| P14_S2_l | P14_S2_k (pass 2) | H4, H6, H7 previously cited via the R31e ledger, line 192 | already satisfied | The file no longer cites `rem:P14.S2.R31e.ledger`. |
| P14_S2_m | P13_S2_b (pass 1) | column datum definition | not for this file | As above. |
| P14_S2_m | P14_S2_h (pass 1) | R31l.L2 and R31l.L3 duplicate R28.L1 and R28.L2: cite them | already satisfied | Their proofs already read "This is R28.L1 / R28.L2". |
| P14_S2_m | P14_S2_h (pass 2) | R28.L1 and R28.L2 proved; new R28.L7 proves `readsCusp_realSide` | applied | Step (P1)(a) of the proof of R31l.L6 now cites `res:P14.S2.R28.L7`, replacing "the argument of R28.L2". |
| P14_S2_n | P13_S2_b (pass 1) | column datum definition | not for this file | As above. |
| P14_S2_o | P13_S2_b (pass 1) | column datum definition | not for this file | As above. |
| P14_S2_o | P14_S2_j (pass 1) | R31n lemmas = R34 lemmas; the ledger can cite them | already satisfied | Closed in Pass 1: R31n.L2–L4b are proved as "This is R34.L3 / L1+L2 / L5 / L4", and the ledger was removed. |
| P14_S2_o | P14_S2_j (pass 2) | all proof steps of R34 now proved; cite directly | already satisfied | R31n already cites R34 and its lemmas directly. No "open" wording remains. |
| P14_S3_a | P6_S10_a (pass 1) | unfold the record of tied symmetric column forms | applied | The definition now exists once, as `res:P14.S4.O12.D1` (P14_S4_f). The paragraph after the \Lean line of R02b.L2 cites O12.D1 (II), and (I) for the level-zero part. |
| P14_S3_a | P7_S6_c (pass 1) | ColsTiedSym is named but not defined | applied | Same edit. Closing `res:P7.S6.R15.Ledger` is for P7_S6_c. |
| P14_S3_a | P14_S4_f (pass 1) | R02c and R03 (e) assume the class number formula; cite W01.L1 | applied | A paragraph at the end of the proof of R02c says that (i) holds for every family (W01.L1, W01). `rem:P14.S3.R03.form` says that (e) holds for every class (W01.L1, W01, P3.S4.R11 (iii)). The statements keep the hypotheses, which are hypotheses of the Lean statements. |
| P14_S3_a | P14_S4_f (pass 1) | define tied symmetric column forms once | applied | Same edit as the first P14_S3_a row. |
| P14_S3_a | P14_S4_f (pass 2) | carried forward: R02c and R03 (e) can cite W01.L1; R09 can point to W01–W13 | applied | Same edit as the class-number row. The R09 part is in P14_S4_c (done there). |
| P14_S3_b | P14_S3_a (pass 1) | the "conditional" sentences on R07a in Step 5 and in status (1) are obsolete | applied | Both now say that R07a is proved from P7.S7.R13, P7.S8.R08.L1, L4, L5 and P7.S7.R13c. They also say that what remains unexpanded behind it is `res:P7.S7.R13.Ledger`, on which R10 rests. |
| P14_S4_a | P8_S6_a (pass 1) | no change needed | already satisfied | |
| P14_S4_a | P14_S2_a (pass 1) | unfold FramePin and ReadsAt | already satisfied | Both notions are now defined in P14_S2_a, in the text before `res:P14.S2.R05a.L4` ("the frame of R at (j,σ) is pinned"; "the Hecke operators are read off at (j,σ) with weight κ_j"). |
| P14_S4_a | P14_S4_c (pass 1) | geometric core and one-map data needed for R14b.L1 | already satisfied | D06 unfolds them (Pass 2). The D06 ledger is narrowed to inner sub-predicates. |
| P14_S4_a | P6_S5_b (pass 2) | a unit proving the Galois output (G1)–(G3) of P6.S5.R12 (O2) | needs a writer | Entry point `GlobalTheory.ConjRatLiftFive.conjRatLift5` (dom 617). It would close `rem:P6.S5.R12.ledger` and `rem:P14.S2.R31e.L1.ledger` (4). |
| P14_S4_a | P6_S8_d (pass 2) | prescribed parameter sets: first coordinates λ_τ(α) | applied | One clause added to `rem:P14.S4.D05.names`, citing `rem:P6.S8.R09.standing` (2) and `ParamMatch.parAt_fst` (src read). |
| P14_S4_a | P14_S4_c (pass 2) | R14b.L5 isolates six unpacking lemmas | already satisfied | The records are now unfolded in D06. The six sub-statements remain item (2) of `res:P14.S4.R14b.L1.ledger`. |
| P14_S4_b | P8_S6_a (pass 1) | no change needed | already satisfied | |
| P14_S4_b | P11_S5_c (pass 1) | four ties at members of layer points belong in Part XIV | already satisfied | Proved as `res:P14.S4.R12a.L3` (Pass 2). |
| P14_S4_b | P14_S4_d (pass 1) | define bundle witness, twisted bundle, twist input (R07 (4)) | needs a writer | Lean: `GlobalTheory.Mem.Top.Bl.BundleWitness`, `...Bl.TwistedBundle`, `GlobalTheory.Mem.R3.TwIn`. The components one level down are in `res:P14.S4.R10a.L2` (W1)–(W3), and `rem:P14.S4.R07.ledger` already points there. |
| P14_S4_b | P14_S4_d (pass 1) | define the recursion datum and the ψ-tie (T1) in R10 | applied | These are now printed in `res:P14.S4.O06` (recursion datum and pins) and `res:P14.S4.R10ac` (T1)–(T3). `rem:P14.S4.R10.ledger` now points to both. |
| P14_S4_b | P14_S4_e (pass 1) | align the R10 remark: O06, O07, O09 are at the level of named records | applied | A closing sentence was added to `rem:P14.S4.R10.ledger`. |
| P14_S4_b | P14_S7_b (pass 1) | R06 (R26): "ambient space of μ0" should be "row space E" | applied | Lean-confirmed. See CHANGED RESULTS. |
| P14_S4_b | P11_S5_c (pass 2) | R12a remark still cites the resolved P11.S5.R07 ledger | applied | Now cites `res:P11.S5.R07` with `res:P11.S5.R07.rem` (c). |
| P14_S4_b | P14_S4_d (pass 2) | bundle witness etc. (repeat) | needs a writer | As in the pass-1 row. |
| P14_S4_b | P14_S4_d (pass 2) | recursion datum and ψ-tie (repeat) | applied | Same edit. |
| P14_S4_b | P14_S7_b (pass 2) | R26 (repeat) | applied | Same edit. |
| P14_S4_b | P11_S5_c (referee 2) | cite `res:P11.S5.R07.rem` (c) | applied | Same edit. |
| P14_S4_c | P8_S6_a (pass 1) | no change needed | already satisfied | |
| P14_S4_c | P13_S3_b (pass 1) | reduce the R14e.L2 (ii) ledger to the cuspidal-product item | already satisfied | Already reduced. R14e.L2.ledger is a "Sources" remark. |
| P14_S4_c | P14_S2_n (pass 1) | state the reversal criterion as item (b0) of R14d.L3 | applied | Lean-confirmed (`star_coeff_of_reverse`). See CHANGED RESULTS. P14_S2_n (I5) now cites (b0). |
| P14_S4_c | P14_S2_n (pass 1) | compare R14d.L1 and L2 with the open saturation steps | already satisfied (obsolete) | Superseded, as the pass-2 note of P14_S2_n says: (I1) is written out in P14_S2_n. |
| P14_S4_c | P14_S4_f (pass 1) | R09 proof restates W01–W13: point to them | applied | One sentence was added to `res:P14.S4.R09.ledger`: rows (1)–(26) are the units W01–W26 (titles checked). The proof already cited W01, W02.L2, W03 and W22. |
| P14_S4_c | P6_S2 (pass 2) | R14f.L1.ledger (1): Input (I) of P6.S2.R08.ledger is now P6.S2.R08.L6, L7 | applied | Item (1) keeps only `localStandard`. The R14f.L3 proof cites L6 and L7. |
| P14_S4_c | P6_S3 (pass 2) | lines 91 and 185 cite the R03 ledger; replace by R03 (d) and R03.L3 | applied | The proof of R14b.L4 (4) now cites `res:P6.S3.R03.L3`. Item (1) of `res:P14.S4.R14b.L1.ledger` is marked closed, because R03.L3's Lean root is the `exists_provA_discreteSeries_archimedeanRallis` named there. Line 91 uses (b) of R03 (lift laws), so I kept (b) and did not add (d). |
| P14_S4_c | P13_S3_b (pass 2) | `rem:P13.S3.R09.ledger` and `ledgerB` are closed | applied | The proof of R14e.L2 (ii) now cites `res:P13.S3.R10.L13` and `res:P13.S3.R10.L12` instead of "the two inputs recorded in ledgerB". |
| P14_S4_c | P13_S5_c (pass 2) | move R14b and P14.S2.R05c before P13.S5.R11 | not for this file | This is the order of the paper; the order of results is kept. |
| P14_S4_c | P14_S2_n (pass 2) | (b0) (repeat, optional) | applied | Same edit. |
| P14_S4_c | P14_S4_d (pass 2) | R14b.L1.ledger (4) frames lemma is now R10ae.L6 | already satisfied | No item (4) remains. The frames lemma is proved in this file as `res:P14.S4.R14b.L6`, with the same inner Lean name. |
| P14_S4_c | P14_S4_f (pass 2) | carried forward: R09 → W units | applied | Same edit as the pass-1 row. The R02c/R03 part was done in P14_S3_a. |

Totals: 50 requests. 25 applied, 17 already satisfied or obsolete, 3 need a writer, 5 not for this file.

## CHANGED RESULTS

res:P14.S4.R06 — clause (R26): "the whole ambient space of μ0" is now "the whole row space E of P(x,i)". Lean: `Formalism.L2.SG.JoinSISel.BaseVectorImageFull` and `GlobalTheory.Fc.R0.H_jOn` give (V0 μ0).map (iota μ0) = ⊤, with iota μ : Amb μ →ₗ EE.
res:P14.S4.R14d.L3 — new item (b0): if conj e_h(f) = e_h(f^∨) for h = 0, 1 and every monic f with f(0) ≠ 0, then e_0 is real-fixed. Lean: `GlobalTheory.GoodIdemReal.star_coeff_of_reverse`, already on the \Lean line. The proof of (b) moved to (b0), and (b) now follows from (a) and (b0).

## LEFT FOR THE CHIEF EDITOR

1. **P14_S2_h (`rem:P14.S2.R30.ledger` (1)) needs a check.** It names `GlobalTheory.ExAtAssembly.exAt_holds` as "item (1) of `res:P14.S4.R14b.L1.ledger`". That item, the archimedean Rallis package behind R14b.L4 (4), is now closed by `res:P6.S3.R03.L3`. The editor of P14_S2_h should check whether `exAt_holds` still belongs in that ledger.
2. **P16_S15 (Appendix D) needs updating.** It lists `res:P14.S4.R14b.L1.ledger` and `res:P14.S4.R14f.L1.ledger`. In the first, item (1) is now closed. In the second, item (1) is narrowed to `Formalism.L2.Th1.H.localStandard`.
3. **Some proofs are printed twice.** The proof of `res:P14.S2.R31i.L5` (b) (P14_S2_l) repeats `res:P14.S2.R30.L5` (P14_S2_h), which has the same Lean root; a pointer is now in place. Also, `res:P14.S4.R14b.L6` (P14_S4_c) and `res:P14.S4.R10ae.L6` (P14_S4_d) both rest on `selfDual_frames_normal_at_level_places_of_charFrame`. A merge is an organisational decision.
4. **Item (b0) of R14d.L3 should be audited.** It is a new item between (a) and (b), and P14_S2_n (I5) now cites it.
5. **Forward citations.** `res:P14.S3.R02c` and `rem:P14.S3.R03.form` (Part XIV §3) now cite `res:P14.S4.W01.L1` and `res:P14.S4.W01` (§4) forward. This is not circular: W01.L1 uses R02b.L1 and R02c.L1, not R02c. The request suggested moving W01.L1 earlier; I did not, because the order is kept.
6. **Three requests need a writer:**
   - the Galois-output unit `conjRatLift5` (P14_S4_a);
   - ordinary definitions of the bundle witness, the twisted bundle and the twist input (P14_S4_b, R07 (4));
   - the column-datum definition for `res:P14.S2.R30ba` (P14_S2_i, carried from P13_S2_b).
7. **Order of the paper.** R14b and P14.S2.R05c are cited before P13.S5.R11 (request from P13_S5_c).
