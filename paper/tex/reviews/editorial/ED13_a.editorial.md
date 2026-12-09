# ED13_a editorial report (2 Dec 2026)

Files: P13_S2_a, P13_S2_b, P13_S2_c, P13_S3_b, P13_S4_a, P13_S4_b, P13_S4_c, P13_S4_d.
Changed: all except P13_S2_b. Each changed file has a section "EDITORIAL, 2 DEC 2026" in its evidence file.
Builds (`<key>_ed2`): all seven changed files OK, 0 undefined control sequences, 0 multiply defined labels; every \cref target in the eight files exists in some section file (checked by script in build/scratch_ed2_ED13_a/check_refs.py).

## APPENDIX A CITATIONS

| file | entry | result | place / reason |
|---|---|---|---|
| P13_S2_a | res:A.1.12 | cited | proof of res:P13.S2.R10.L6, (c) with N = 2 and (a) for vol(B); psi entire, so abs(psi)^2 is bounded and integrable on the ball |
| P13_S2_a | res:A.3.8 | cited | proof of res:P13.S2.R10.L6: (a) full lattice, (b) fundamental domain and vol = covol, (c) covol = 1 with J = multiplication by -i (dual for Re<,> is i Gamma by hypothesis (i)); Cassels reference dropped |
| P13_S2_a | res:A.3.14 | cited | proof of res:P13.S2.R10.L3 (N_1 = a <= N_2 = b; a = 0 treated first); Horn--Johnson dropped |
| P13_S2_a | res:A.3.15 | cited | Step 2 of the proof of res:P13.S2.R10.L4, part (b) with A_tau = C_tau Gamma_tau, B_tau = Gamma'_tau; Horn--Johnson dropped |
| P13_S2_a | res:A.8.13 | cited | proof of res:P13.S2.R10.L8 (b) (part (i), zeros of theta_{0,0}) and proof of res:P13.S2.R10.L9 (a) (parts (ii)--(iv)); Chandrasekharan and Weber references replaced |
| P13_S3_b | res:A.7.8 | cited | proof of res:P13.S3.R10.L11 (Bruhat, part (a); only the union is used) and rem:P13.S3.R10.ledgerA; Digne--Michel dropped |
| P13_S3_b | res:A.7.10 | cited | proof of res:P13.S3.R10.L11 ("Mackey formula", same formula) and rem:P13.S3.R10.ledgerA; Serre dropped |
| P13_S4_a | res:A.3.10 | cited | Step 2 of the proof of res:P13.S4.R15.L18 (full lattice of the s-dimensional space V_0, i = 1); bibliographic reference dropped. Not used elsewhere in the file (the theorem res:P13.S4.R15 itself does not invoke it) |
| P13_S4_a | res:A.4.17 | cited | data paragraph "The scheme Z_lambda and its points" (Serre replaced) and proof of res:P13.S4.R15.L17 (a) |
| P13_S4_a | res:A.4.19 | cited | Step 4 of the proof of res:P13.S4.R15.L18: (b) for the existence of pi_lambda, (a) for the product formula in eq:P13S4R15-pf |
| P13_S4_a | res:A.4.20 | cited | Step 4 of the proof of res:P13.S4.R15.L18, part (a) (N(D) = abs(d_K)); Neukirch replaced |
| P13_S4_a | res:A.9.17 | cited | proof of res:P13.S4.R15.L1, part (e) (additivity of length); Atiyah--Macdonald replaced |
| P13_S4_a | res:A.9.18 | cited | data paragraph "The Gauss extension" (part (c); Bourbaki replaced) and proof of res:P13.S4.R15.L8 ("Gauss property of v'") |
| P13_S4_b | res:A.3.8 | cited | proof of res:P13.S4.R23.L6, "M is finitely generated", part (a); Neukirch replaced |
| P13_S4_c | res:A.3.10 | cited | Step (2b) of the proof of res:P13.S4.R02.L6, now stated as applied in the real span (dimension dn) of the image of M, where it is a full lattice; bibliographic reference dropped |

Item C (P13_S2_a), corrected: the proof of res:P13.S2.R10.L9 (a)(iii) wrote j(tau) = 256 (f^24 - 16)^3 / f^24; corrected to j(tau) = (f^24 - 16)^3 / f^24. Checked against the Lean (`GlobalTheory.IndefiniteRowSideFullHecke.ThetaConstantWeber.WeberCubic`: (X - 16)^3 - j X = (X - f^24)(X + f1^24)(X + f2^24), concluded by `GlobalTheory.T.weberFunctionsRootsOfCubic_of_halfPeriodDiff`) and A.8.13 (iv); at tau = i, 48^3/64 = 1728. The statement of L9 was already right and is unchanged.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P13_S2_a | P13_S2_b p1 | keep label rem:P13.S2.R10.ledger | already satisfied | label present, cited from res:P13.S2.R03.rem (2) |
| P13_S2_b | P13_S2_a p1 | definition unit for the column datum | needs a writer | large (fields, families, kernels, five ties); its home is Part VI/VII, not this job. Lean entry points: Formalism.L2.DIV.KerChain.ofCol, GlobalTheory.ColRows.KerSide, GlobalTheory.ColRows.Reads, GlobalTheory.IndefiniteRowSideFullHecke.PlaceLogThetaBounds.HostTie, GlobalTheory.ColRows.hostTie_stdKer |
| P13_S2_b | P13_S2_a p1 | R03 Ledger may refer to rem:P13.S2.R10.ledger | already satisfied | res:P13.S2.R03.rem (2) ends with that reference |
| P13_S2_b | P13_S2_a p2 | column datum unit (repeat) | needs a writer | as above |
| P13_S2_b | P13_S3_a p2 | label_index.tsv additions | not for this file | generated index |
| P13_S2_c | P13_S2_b p1 | R13 to cite R03.rem (2) for (K4), (K5) | applied | old wording gone; proof of R13 (b) now: (K4) is Step 7 of the proof of R03, (K5) is the item of R03.rem (2) (the remark now proves (K4) and keeps only (K5) open) |
| P13_S2_c | P13_S2_b p2 | same, carried forward | applied | same edit |
| P13_S3_b | P14_S4_c p1 | R14e.L2 (ii) rests on R10 via R10.family | already satisfied | informational; ledgerB already says the property is proved |
| P13_S4_a | P13_S4_b p1 | file b prints a dictionary | already satisfied | informational |
| P13_S4_a | P13_S4_c p1 | R15.Rem on j = m; L1--L13 at j = m | already satisfied | Rem names theorem_zero_of_named_inputs and lists the lemmas not using j < m |
| P13_S4_a | P13_S4_c p1 | derivation of (C) duplicated in R02.L6 | already satisfied | no hypothesis (C) any more; R15 proves the bound in L18, L19; cross-references added on the P13_S4_c side |
| P13_S4_a | P13_S4_b p2 | dictionary maintained | already satisfied | informational |
| P13_S4_a | P13_S4_c p2 | R15.Rem to cite R02.L6 directly | applied | "the lemmas preceding R02" replaced by \cref{res:P13.S4.R02.L6} |
| P13_S4_b | P13_S4_a p1 | label (H)/(I) paragraphs; extend dictionary | applied (dictionary) | dictionary extended (S_w, S°_w, d_kappa, norms, mls, P_2 = P, pointer to R15.Ledger for (Z1)--(Z7)); paragraph labels not added (unnumbered \paragraph, no precedent): left for the chief editor |
| P13_S4_b | P13_S4_c p1 | none required | already satisfied | |
| P13_S4_b | P13_S4_e p1 | (H1) last condition derived only in R03 (I1) | applied | parenthesis after (PAR7): derived in (I1) of the proof of R03 via R03.L5, which cites a uniformisation theorem at statement level (R03.ledger) |
| P13_S4_b | P13_S4_e p2 | same, via R03.L5 | applied | same edit |
| P13_S4_c | P13_S4_a p1 | Step 1 sentence on hypothesis (C) | already satisfied | Step 1 uses R15.L13 with (I)--(V) |
| P13_S4_c | P13_S4_a p1 | Steps 2--4 duplicate R15.L18, L19 | applied | cross-references added in Steps 2 and 4; derivation kept (covers j = m, hypotheses in (Q)-form); full replacement left for the chief editor |
| P13_S4_c | P13_S4_b p1 | top datum laws not unfolded | obsolete | (O8) of file b now unfolds them (pass 2) |
| P13_S4_c | P13_S4_e p1 | list the seventeen record identities | needs a writer | 17 = 5 fields of GlobalTheory.FormTies.FormTieK + 12 of GlobalTheory.OnTies.OnTie (read with src); four involve class-sum data not introduced in the file; Lean pointer added to "Records" |
| P13_S4_c | P13_S4_e p1 | base theta lattice: cross-reference to R04 | applied | in the statement of R02.L3 and in the proof of R02.L4 (ii) |
| P13_S4_c | P13_S4_h p1 | lambda_j clash with lambda-weights | needs a writer | cross-file notation change (pairs of runs in P13_S4_c, P13_S4_e); R08.D2 already warns |
| P13_S4_c | P13_S4_b p2 | (O8) now unfolds Top, Core, laws | already satisfied | informational |
| P13_S4_c | P13_S4_e p2 | list the 17 identities; cite R04 | needs a writer | R04 part applied (see above); the list is the open part |
| P13_S4_d | P13_S4_b p1 | move R39.D1 (d) to first use | not for this file | a move between files; chief editor |
| P13_S4_d | P13_S4_e p1 | (Pg) omits 0 <= T of LeafPage | already satisfied | (Pg) prints "T^O, S_c, eta, b', v_{d,2} >= 0"; LeafPage read with src |
| P13_S4_d | P13_S4_h p1 | cite R08.D2 in R39.D2 and R08.D2 (c), R08.L4 (b) in L4 (a) | applied | citations only; same Lean declarations (Cons.kaR, lR, fR) |
| P13_S4_d | P13_S4_h p1 | integrator: forward reference to R08.D1, notation across chunks | not for this file | chief editor |
| P13_S4_d | P13_S4_b p2 | R39.L14 and intChart_exists | already satisfied | L14 (b) has the chart existence as hypothesis; L4 (g) points to R39.R1 |
| P13_S4_d | P13_S4_e p2 | 0 <= T clause (repeat) | already satisfied | as above |

Totals: 31 requests; applied 9, already satisfied or obsolete 14, needs a writer 5, not for this file 3.

## CHANGED RESULTS

res:P13.S4.R02.L3 -- cross-reference only: the statement now says where the base theta lattice is defined (res:P13.S4.R04); content unchanged
res:P13.S4.R39.D2 -- cross-references only: kappa-, lambda- and phi-weights now cited to res:P13.S4.R08.D2 (b)--(d); content unchanged

(No statement was changed in content. The correction of the factor 256 is in the proof of res:P13.S2.R10.L9, not in its statement.)

## LEFT FOR THE CHIEF EDITOR

1. Column datum definition unit (requests of P13_S2_a to P13_S2_b): belongs in Part VI or VII; entry points listed in the table.
2. Labels for the paragraphs "The hypotheses" and "The conclusion clauses" of P13_S4_b: a \label on an unnumbered \paragraph would resolve to the enclosing section; making them numbered units (for example a definition) is a structural choice. res:P13.S4.R15.Ledger keeps "stated before \cref{res:P13.S4.R23.L1}".
3. Duplication of the Gauss-term and numerical derivations: res:P13.S4.R02.L6 Steps 2--4 and res:P13.S4.R15.L18, L19. Cross-references now link them; replacing Steps 2--4 by a citation needs a printed matching of (Q1)--(Q5) with (I)--(VI) and a separate treatment of j = m.
4. The seventeen identities of level-compatibility (OnTie with FormTieK) are still summarised, not listed, in the paragraph "Records" of P13_S4_c.
5. The letter lambda_j for the automorphisms of a pair of runs (P13_S4_c, P13_S4_e) against the lambda-weights (P13_S4_d, P13_S4_h); the forward reference of P13_S4_d to R08.D1; the notation of index objects across chunks d, e, h; moving R39.D1 (d).
6. label_index.tsv additions requested by P13_S3_a.
7. For the film check (paper changes are checked against finished videos): the only mathematical correction in this job is the factor 256 in the proof of res:P13.S2.R10.L9 (a)(iii); statements unchanged. All other edits are citations and cross-references.
8. In Step (2b) of res:P13.S4.R02.L6 the phrase "up to a factor arbitrarily close to 1" is now unnecessary (A.3.10 notes the minima are attained); left as it is, harmless.
