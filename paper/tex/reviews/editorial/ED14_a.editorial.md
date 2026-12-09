# ED14_a — editorial pass, 2 Dec 2026

Files: `P14_S2_a.tex`, `P14_S2_b.tex`, `P14_S2_c.tex`, `P14_S2_d.tex`, `P14_S2_e.tex` (all five changed). Each evidence file has a new section "EDITORIAL, 2 DEC 2026". Builds `P14_S2_{a..e}_ed2`: all OK, 0 undefined control sequences, 0 multiply defined labels, and every `\cref` target exists in some section file (checked by script).

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P14_S2_a | `res:A.4.25` | cited: (c) at `res:P14.S2.R05d`, proof of (vi)(a), which is (c)(i)-(iv) exactly (checked against `GlobalTheory.Published.TameQuotient`; the arithmetic Frobenius lifts of the entry are the "Frobenius elements at B" of the conventions); (a) in the proof of (vi)(b) (Kummer cocycle onto $\Z/\ell^{\mathsf r}$ on $I_B$); `rem:P14.S2.R05d.ledger` no longer says there is no Appendix A entry. Not cited in `res:P14.S2.R05`: there "wild inertia group" is only a notion inside (t1.9), and (e4) is derived through R05d. |
| P14_S2_b | `res:A.5.35` | cited at `res:P14.S2.R05h.L1`, proof of (i); the unitarity hypothesis on $\mu$ added in the entry holds by (CF1) of `res:P14.S2.R30ab`~(c), now stated at the place of use. |
| P14_S2_b | `res:A.7.6` | cited (d) at `res:P14.S2.R05h.L1`, proof of (ii) Step 4 (trivial bound). The passage from the Satake multiset to the Frobenius eigenvalues uses the laws of the admissible map, not the entry, and the text says so. |
| P14_S2_c | `res:A.4.14` | cited (c) in the proof of `res:P14.S2.R26.L2` (automorphism of $\C_p$ extending an isomorphism of countable subfields). |
| P14_S2_c | `res:A.4.19` | cited (b) in the proof of `res:P14.S2.R26.L7`~(a) (weak approximation at the places $w_\omega\mid p$, applied entrywise). Cited (a) in the proofs of `res:P14.S2.R26.L8`~(b) and `res:P14.S2.R26.L10`. In L10 the product formula for $\alpha\in F^\times$ had been attributed to L8 (b), which covers only $E^\times$; it now cites A.4.19 (a). |
| P14_S2_c | `res:A.4.24` | cited at `res:P14.S2.R03.L6`, proof of step (2). |
| P14_S2_c | `res:A.4.36` | cited (a) for $\psi_0$ in the proof of `res:P14.S2.R26.L10` and for (C8) in `res:P14.S2.R26.L3`; cited (b), with $V=F$ and $B(y,\beta)=y\beta$, for $\psi=\psi_0(\alpha\,\cdot)$ in L10. |
| P14_S2_c | `res:A.5.34` | cited at `res:P14.S2.R26.L10` (self-dual measures at $\A_\infty$ and $F_v$). |
| P14_S2_c | `res:A.6.12` | cited (a) at `res:P14.S2.R26.L3` (Haar's theorem for standard systems and in (C1); transport of Haar measures in (G1)); cited (c) for the unimodularity of $U_J(\A)$ in (C1). |
| P14_S2_c | `res:A.6.13` | cited (c) at `res:P14.S2.R26.L3`, reduction of (C2) (the orbit form, with the same hypotheses). |
| P14_S2_d | `res:A.4.14` | cited (c) at `res:P14.S2.R06.L10` (two embeddings of a countable field into $\C$; also $\overline\Q_g\cong\C$). Also cited (a) at `res:P14.S2.R06.L1` (host tie; automorphism $\gamma$ of $\Qbar$) and at `res:P14.S2.R11.L4` Step 3 ($\phi=\tau\circ\kappa$). |
| P14_S2_d | `res:A.4.25` | cited (a) at `res:P14.S2.R06.L9` (surjective Kummer character; $P_{\mathcal V}=\bigcap\ker\theta_n$) and at `res:P14.S2.R11.L7` (structure of tame inertia). `res:P14.S2.R06.L3` is not cited separately: its proof uses tame inertia only through L9, which now cites the entry. |
| P14_S2_d | `res:A.4.30` | cited at `res:P14.S2.R06.L13` and in `res:P14.S2.R06.ledger`. |
| P14_S2_d | `res:A.4.43` | cited (b) at `res:P14.S2.R11.L5`, Step 3 ($L=E$, $K=K_{\mathfrak i}$; checked against `GlobalTheory.T.zariskiDense_rationalPoints_definiteUnitary_charZero`). |
| P14_S2_d | `res:A.7.6` | cited (b) at `res:P14.S2.R06.L12` (inverse double cosets; this replaces Cartier). |
| P14_S2_e | `res:A.4.14` | cited (c) at `res:P14.S2.R14.L9` (readings) and (d) at `res:P14.S2.R14.L7`, step (3b). |
| P14_S2_e | `res:A.4.25` | cited (a), (b) at `res:P14.S2.R14.L10`~(b). |
| P14_S2_e | `res:A.4.43` | cited (b) at `res:P14.S2.R14.L11` ($L=\mathcal L$, $K=\C$). |

18 of the 18 (file, entry) pairs are cited, and 0 are not cited.

**Item C (P14_S2_d), corrected.** In the proof of `res:P14.S2.R06.L12`, $B_w=\{(Nw)^{(n_V-1)/2}\alpha_{\mathsf c}^{-1}\}$ is now $\{(Nw)^{(1-n_V)/2}\alpha_{\mathsf c}^{-1}\}$. This matches the Lean definition `GlobalTheory.HeckeFrob.twEig` ($\alpha_i^{-1}(\mathrm{normV}\,w)^{(1-n)/2}$), the declaration `GlobalTheory.HeckeFrob.twisted_reciprocity_unramified_and_frobenius_eigenvalues_eq`, and `res:A.7.6`~(b). The printed statement of L12 was already correct and is unchanged.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S2_a | P11_S2_d (p1) | R05f: cite P11.S2.R17.L1 for (BK3)-(BK5); drop the Ledger remark | already satisfied | R05f now proves (BK1)-(BK5) in full, and its remark is an ordinary one |
| P14_S2_a | P13_S2_b (p1) | definition unit for the column datum (R30ba) | not for this file | R30ba is in P14_S2_i |
| P14_S2_a | P14_S2_m (p1) | R05 (N2.8)/(t1.8)/(t1.9), R05b (d)/(e): print the L7 (c) forms or cite L7 (c) | applied | (N2.8) now cites `res:P14.S2.R31l.L7`~(c), in the Theorem G datum form; the Lean confirms it (`PairUAlt`/`IsGalUAlt`/`Aw`/`LocalConditionsAbovePrime`). The proof of R05b (e) now derives the agreement clause (`aw_of_away`). (t1.9) was already in this form. |
| P14_S2_a | P14_S8 (p1) | R05b (g): l-adic parameter above l | applied | proof of (g) cites `res:A.4.8`~(c) |
| P14_S2_a | P14_S8 (p1) | R05b (b): unlinked products | applied | proof of (b): "a case of `res:A.7.1`~(g)" |
| P14_S2_a | P14_S8 (p1) | R05b (g) = A.4.8 (c) with law (one) | applied | same edit as above; law (one) was already cited |
| P14_S2_a | P14_S8 (p1) | R05b (b) = a case of A.7.1 (g) | applied | same edit as above |
| P14_S2_a | P11_S2_d (p2) | same as p1 | already satisfied | as above |
| P14_S2_a | P13_S5_c (p2) | move R05c or P14.S4.R14b before P13.S5.R11 | not for this file | reordering across Parts; this pass may not move anything |
| P14_S2_a | P14_S2_m (p2) | same as p1 | applied | as above |
| P14_S2_b | P11_S5_d (p1) | R05i.ledger lists P11.S5.R10b as "Ready C" | already satisfied (obsolete) | no such status left in the file |
| P14_S2_b | P13_S2_b (p1) | column datum definition unit | not for this file | P14_S2_i |
| P14_S2_b | P14_S2_i (p1) | cite R30ab (c), (CF1), (CF2) instead of R30ab.ledger | already satisfied | done in Pass 2 |
| P14_S2_b | P11_S5_d (p2) | R05i.ledger: P11.S5.R10b (a)-(d) proved via L1-L5 up to Ledger (a)-(e); R05i.L2 must not use R10b | applied | wording aligned; checked that the proof of R05i.L2 does not use R10b |
| P14_S2_b | P14_S2_i (p2) | same as p1 | already satisfied | |
| P14_S2_c | P13_S2_b (p1) | column datum definition unit | not for this file | P14_S2_i |
| P14_S2_c | P14_S2_l (p1) | one resolution for the shared open items ((P2) of rem:P14.S2.R03.L1.ledger) | needs a writer | cross-reference added: (a), (b) of `rem:P14.S2.R03.L1.ledger` are open item (3) of `rem:P14.S2.R30.ledger`. The proofs are open: `GlobalTheory.Mem.Col2.TC.canon_ok` → `Formalism.L2.Col.twIdx_ok_closed` (dom 287) and `GlobalTheory.Mem.Col2.TC.laws_of_ok` (dom 91) |
| P14_S2_d | P13_S2_b (p1) | column datum definition unit | not for this file | P14_S2_i |
| P14_S2_d | P14_S2_b (p1) | R06.D1 (c): name the base-change record explicitly | applied | (A11) now points to the base-change record of (X6) of `res:P3.S4.R01e` and lists its components; cross-reference only (components confirmed in `GlobalTheory.HeightCounting.AUSideAlt`) |
| P14_S2_d | P14_S4_d (p1) | R06.L2 input (i): cite P14.S4.R10ac.L2 | already satisfied | already cited; the ledger no longer lists it |
| P14_S2_d | P14_S2_b (p2) | same as p1 | applied | as above |
| P14_S2_d | P14_S4_d (p2) | same as p1 | already satisfied | |
| P14_S2_e | P13_S2_b (p1) | column datum definition unit | not for this file | P14_S2_i |
| P14_S2_e | P14_S4_b (p1) | full lambda-tie of P14.S4.R07 (2) now printed | already satisfied | no change was needed |
| P14_S2_e | P3_S4_a (p2) | P3.S4.R01e (X6) fully unfolded; update prose and ledger references | applied (this file) | the stale `\cref{res:P3.S4.R01e.ledger}~(iii)` was removed at the Stage B1 conventions and in `rem:P14.S2.R14.ledger`; the theta record is now said to be stated in full in (X6). The parts for P11_S1, P14_S2_i, P16_S15 and the Appendix D tables are not for this job |
| P14_S2_e | P14_S4_b (p2) | same as p1 | already satisfied | |

Totals: 26 requests, of which 10 were applied, 9 were already satisfied or obsolete, 1 needs a writer, and 6 are not for these files.

## CHANGED RESULTS

res:P14.S2.R05 — (N2.8): the six conclusions of Theorem G are now stated in the form of a Theorem G datum, `res:P14.S2.R31l.L7`~(c) (agreement away from $\ell$; de Rham condition at the places of type Nc). Confirmed against the Lean. The statements of R05b (d)/(e) refer to (N2.8) and so inherit this form; their wording is unchanged.
res:P14.S2.R06.D1 — (A11): cross-reference to the base-change record of (X6) of `res:P3.S4.R01e`. The content of the definition is unchanged.

## LEFT FOR THE CHIEF EDITOR

- P13_S2_b (sent to all five files): the definition unit for the column datum and block data (`res:P14.S2.R30ba`, P14_S2_i) is outside this job.
- P13_S5_c: `res:P14.S2.R05c` and `res:P14.S4.R14b` are cited in `res:P13.S5.R11` before they appear in the paper. The fix is to move them or the point conditions earlier, and this pass may not move results.
- P14_S2_l: the open items shared by P14_S2_c, f, h and k need one writer. For P14_S2_c and P14_S2_h these are the two column-input checks named above (287 and 91 declarations). Items (e) of `res:P14.S2.R09.ledger` and H6, H7 of `rem:P14.S2.R31e.ledger` are in other files.
- P3_S4_a: the same clean-up of `res:P3.S4.R01e.ledger` references is asked of P11_S1, P14_S2_i, P16_S15 and the Appendix D tables.
- P14_S2_e, `res:P14.S2.R14.L7` step (3b). The clause "an embedding of a countable subfield into $\C$ extends to a field of cardinality at most $2^{\aleph_0}$" is A.4.14 (d) and is now cited. The text then says the extension goes "first to Frac $O_\alpha$ and then to Frac $O_{\alpha,s}$". The second step extends an embedding of a field that may be uncountable, which (d) does not cover. The formal route (`GlobalTheory.EmbExt.exists_side_embeddings`) was not read. A referee may want to check that this description of the route is accurate. No edit was made.
- P14_S2_d: unchanged by this pass, the build still reports 2 overfull boxes (max 16pt). P14_S2_b reports 4 overfull boxes (max 13pt).
