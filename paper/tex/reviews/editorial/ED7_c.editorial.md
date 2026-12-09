# Editorial pass ED7_c (2 Dec 2026): P7_S7_j, P7_S7_k, P7_S8

Files changed: `sections/P7_S7_j.tex`, `sections/P7_S7_k.tex` (each with an "EDITORIAL, 2 DEC 2026" section appended to its evidence file). `sections/P7_S8.tex` is unchanged. Builds: `P7_S7_j_ed2` OK (37 pages, 0 undefined control sequences, 0 multiply defined labels); `P7_S7_k_ed2` OK (20 pages, 0 / 0). The undefined references are all to labels in other files, including `res:A.10.10` (P15_S10.tex) and `res:A.4.15` (P15_S4.tex).

## APPENDIX A CITATIONS

### P7_S7_j

- **res:A.10.10** (Witt vectors, strict p-rings, Teichmueller representatives): **cited** at two places.
  - In the proof of `res:P7.S7.R41a.L14` (a), line 328, as "(\cref{res:A.10.10}(a) with $\kappa=\overline{\F}_p$)". This replaces "(Serre, Local Fields, Chapter II, Sections 4 to 6)". Part (a) gives everything used there: W(Fbar_p) is a complete DVR with maximal ideal pW and residue field Fbar_p; K_0 has characteristic 0, is complete for p^{-v_p}, has |K_0^x| = p^Z and unit ball W; the Teichmueller representatives are the roots of unity of order prime to p, so a primitive (p^2-1)-th root exists; the Frobenius is an automorphism with F(z) - z^p in pW. In this subsection sigma is the Witt vector Frobenius (conventions, line 8).
  - In the proof of `res:P7.S7.R41a.L15` (b), line 365, for the congruence sigma(y) ≡ y^p mod pW(Fbar_p).
  - Parts (b) and (c) of the entry are not used in this file.
- **res:A.4.15** (completion of an absolute value; extension to algebraic extensions): **cited** in the proof of `res:P7.S7.R41a.L16`, line 389. Part (a) gives the extension to the completion of K_c. Only existence is used there, so the continuity condition in the uniqueness clause does not arise. Part (b) gives the unique extension to an algebraic closure K' of the completion. The Neukirch reference and its gloss were dropped. One clause was added: "the extension is ultrametric, since |n| <= 1 for n in Z". Part (b) of the entry does not say that the extension is ultrametric, and L16 asserts it.
  - The brief names `res:P7.S7.R41a.L14` ("absolute value on K_0") as the place of use. A.4.15 is **not used there**: L14 defines the absolute value on K_0 directly as p^{-v_p}, and its completeness comes from A.10.10(a), which is now cited. The real place of use is L16, which matches the pass-1 Appendix request 2 in P7_S7_j.evidence.md.

### P7_S7_k

- List A is empty.

### P7_S8

- List A is empty. See LEFT FOR THE CHIEF EDITOR for classical facts in the proof of `res:P7.S8.R08.L8` that existing entries now cover.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P7_S7_j | P7_S5_e (pass 1) | D3 preamble "In (A2) to (A11)" should be "(A2) to (A9)" | applied | Lean `FormalGroupSystem.admitted` has 13 conjuncts, printed as (A1)–(A9) plus (A2b), (A2c), (A3b), (A5b); `adm11` = Low(j,v,0) = printed (A9). Aligned with it: the remark after the Lean line ("numbering (A1) to (A11)" changed to "(A9)"), the introduction ("eleven admissibility conditions" changed to "thirteen"), and the P7_S7_k cross-reference (see the next table). |
| P7_S7_j | P7_S8 (pass 1) | unfold the (GC) records so that ledger items (L1)–(L3) of R08 can be written | already satisfied (obsolete) | P7_S8 now unfolds the records in `res:P7.S8.R08.D1`. (E), (S), (N) and (H2) are proved in `res:P7.S8.R08.L9`, `L8`, `L10`, `L7`, and the ledger says that every step is proved. Nothing to do in P7_S7_j. |
| P7_S7_j | P7_S5_e (pass 2) | same as pass 1: "(A2) to (A9)" | applied | Same edit as the first row (a duplicate request). |
| P7_S7_k | P7_S8 (pass 1) | unfold the (GC) records (ledger L1–L3 of R08) | already satisfied (obsolete) | As above: done in P7_S8 itself (D1, L7–L10). |
| P7_S8 | P7_S7_h (pass 1) | discharge (H2) of R13a (y_v M_G ⊆ M_G, y_v M^na ⊆ M^na) in the proof of R08 | already satisfied | `res:P7.S8.R08.L7` proves both inclusions: M^na through R40.L4, M_G through the Weyl factor in R41a.L12(c). The proof of R08 (Adm10/Adm11 bullet, line 325) cites it as discharging `res:P7.S7.R13a.rem` (c). |
| P7_S8 | P7_S7_i (pass 1) | "(HII) from (P4), \cref{res:P7.S7.R41.ledger}" should cite R41.L5 | already satisfied | Line 323 now reads "The hypothesis (HII) holds eventually by \cref{res:P7.S7.R41.L5}, from (P4) and (Adm1)". R41.L5 ("The hypothesis (HII) eventually", P7_S7_i.tex:364) assumes exactly N_1 <= K_CN log x and (Adm1). |

Additional alignment (no list B item; follows from the first row):

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P7_S7_k | (this pass) | (R1) "the clause (A11) of the admissibility" should be (A9) | applied | Line 15. Low(j,v,0) is printed as (A9) in R41a.D3, and P7_S5_e also calls it (A9). Cross-reference fix only. |

## CHANGED RESULTS

none

The printed statement of `res:P7.S7.R41a.D3` is unchanged: its clause list and labels are as before. Only the range in the preamble, "In (A2) to (A9)", was corrected to match the printed labels. The other edits are in proofs, remarks, the introduction, and the introductory paragraph of P7_S7_k.

## LEFT FOR THE CHIEF EDITOR

1. **P7_S8, proof of `res:P7.S8.R08.L8` (line 88), uncited classical facts.** These are not in this job's list A, so they were left as they are.
   - (a) "By standard properties of Witt vectors over the finite field F_1 …": the CDVR structure, σ_std(y) ≡ y^p, and σ_std^{n'} = id on Teichmueller digits are covered by `res:A.10.10`(a) (finite κ with p^h elements).
   - "Hensel's lemma lifts y_0" is covered by `res:A.4.16`: g = X^2 − c, with g'(y_0) = 2y_0 a unit since p ≠ 2.
   - Line 90, "(Serre, Local Fields, Chapter II, §2)": the integral closure of a complete DVR in a finite extension is a complete DVR, finite over it. `res:A.4.17` gives finiteness and the DVR property of the localisations, but not uniqueness of the maximal ideal or completeness. It is not an exact match.
   - Suggest that a later pass cite A.10.10(a) and A.4.16 at line 88.
2. **Other files that describe the admissibility of `res:P7.S7.R41a.D3`.** Searched the sections with Grep: no other file refers to an (A10) or (A11) of R41a.D3. P7_S5_e already uses (A9) for Low. The "(A1)--(A11)" in P7_S7_d.tex:294 belongs to a different definition (local segment instances), which really has eleven clauses. No action needed.
3. **`res:A.4.15` brief entry.** The "places of use" for P7_S7_j names L14. The correct place is L16. This matters only if the appendix's list of places of use is generated from the briefs.
