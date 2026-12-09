# Editorial pass ED3_a (2 Dec 2026): P3_S4_a, P3_S4_b, P3_S4_c

Briefs: `tex/build/scratch_appx/edit_for/P3_S4_{a,b,c}.md`. Lists A are empty for all three files; there is no list C. List B: 1 + 4 + 4 = 9 requests.
Files changed: `P3_S4_b.tex`, `P3_S4_c.tex` (line ends kept: CRLF), with an "EDITORIAL, 2 DEC 2026" section appended to their evidence files. `P3_S4_a.tex` is unchanged.

## APPENDIX A CITATIONS

- P3_S4_a: no entries in list A; nothing cited.
- P3_S4_b: no entries in list A; nothing cited.
- P3_S4_c: no entries in list A; nothing cited.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P3_S4_a | P7_S8 (pass 1) | unfold the records of (GC) so that (L1)-(L3) of res:P7.S8.R08.ledger can be written | obsolete | (GC) is now unfolded in res:P7.S8.R08.D1 (P7_S8 itself), and res:P7.S8.R08.ledger lists (L1)-(L3) as proved (res:P7.S8.R08.L8, L9, L10). No P3_S4 file refers to (GC). |
| P3_S4_b | P6_S10_b (pass 1) | R21b's Lean line lists `numsL_wtsL_fam`, `nums_wts_of_tuSize`; their printed form is now res:P6.S10.R16.L2 | applied | Paragraph added after the proof of res:P3.S4.R21b: the formalization derives (i) (first Lean name) and the bound of (ii) (second name) from the numerical and weight conditions, which hold eventually (fourth and fifth names); the clauses used in Part VI are res:P6.S10.R16.L2, with the differences explained in res:P6.S10.R16.L2.rem; the printed proof takes what it needs directly from the parameter record. Checked with `settingF_of` (src), `numsL_wtsL_fam`, `nums_wts_of_tuSize`, `fifthLevelSizes_of_weights`. Statement unchanged. |
| P3_S4_b | P7_S8 (pass 1) | unfold (GC) | obsolete | As for P3_S4_a. |
| P3_S4_b | P13_S4_d (pass 1) | definitions of the kappa-weights and the derived lambda_j, phi_j (`DIV.Cons.kaWt`, `lWt`, `fWt`) are printed nowhere; add them where the run data are defined and point D2 to them | already satisfied | They are now printed as res:P13.S4.R08.D2 (P13_S4_h). Added one sentence at the end of (A4) of res:P3.S4.R08a: the kappa-, lambda- and phi-weights formed from these integers are defined in res:P13.S4.R08.D2 (no new condition; Lean `kaWt` read: built from `kaBig`, `kaSmall`). The pointer of res:P13.S4.R39.D2 is in P13_S4_d (see below). |
| P3_S4_b | P13_S4_d (pass 2) | same request: print `kaWt`, `lWt`, `fWt`; point res:P13.S4.R39.D2 to them | already satisfied | Same as the row above (one edit for both). |
| P3_S4_c | P7_S8 (pass 1) | unfold (GC) | obsolete | As for P3_S4_a. |
| P3_S4_c | P14_S4_f (pass 1) | the open item of rem:P3.S4.R22c.ledger is that of res:P14.S4.O12.ledger | obsolete | Neither remark has an open item now: rem:P3.S4.R22c.ledger derives (F1)-(F3) from res:P14.S7.R06b, and res:P14.S4.O12.ledger states that res:P14.S4.O12.L2 closes the route noted in rem:P3.S4.R22c.ledger. |
| P3_S4_c | P14_S7_a (pass 1) | merge or cross-reference rem:P3.S4.R22c.ledger with the remark on R06b; (F1)-(F3) can cite res:P14.S7.R06b | already satisfied | rem:P3.S4.R22c.ledger matches (F1), (F2), (F3) with res:P14.S7.R06b (i), (ii), (v)/(iii)/(iv); the note before the proof of R22c cites R06b; rem:P14.S7.R06b.ledger cites back and records condition (b) (res:P14.S7.R06c.Ledger). |
| P3_S4_c | P14_S4_f (pass 2) | additionally cite res:P14.S4.O12.D1 and res:P14.S4.O12.L1 | applied | In rem:P3.S4.R22c.ledger: "tied symmetric column forms of res:P14.S4.O12.D1 (II)", and "these five statements are proved in res:P14.S4.O12.L1 (i) to (v), for the level-zero part of the forms" (checked against O12.L1 and the proof of R06b as they stand). Remark only. |

Totals: 9 requests; applied 2; already satisfied or obsolete 7 (already satisfied 3, obsolete 4); needs a writer 0; not for this file 0.

## CHANGED RESULTS

none

(The two sentences added in P3_S4_b and the two citations added in P3_S4_c are cross-references: one sentence at the end of (A4) of res:P3.S4.R08a pointing to res:P13.S4.R08.D2, an unnumbered paragraph after the proof of res:P3.S4.R21b, and citations inside the remark rem:P3.S4.R22c.ledger. No condition, hypothesis or conclusion of a numbered result was changed.)

## LEFT FOR THE CHIEF EDITOR

1. P13_S4_d, res:P13.S4.R39.D2 (not in this job): it still cites res:P3.S4.R08a for "its kappa-weights kappa_j" and for the families lambda_j, phi_j. These are defined in res:P13.S4.R08.D2, and in Part III the symbol kappa_j is a different number, kappa_j = (k+(2j-1)(t+1))/2 of res:P3.S4.R07a (d) (used in (A5) of res:P3.S4.R08a and in res:P3.S4.R16a). The two citations in R39.D2 should point to res:P13.S4.R08.D2 (or to both: R08a for the identities (A4), R08.D2 for the weights).
2. Builds: P3_S4_b_ed2 OK (28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt); P3_S4_c_ed2 OK (27 pages, 0 undefined control sequences, 0 multiply defined labels; the 19 overfull boxes are `\Lean` lines, as in the closure build). New `\cref` targets (res:P13.S4.R08.D2, res:P6.S10.R16.L2, res:P6.S10.R16.L2.rem, res:P14.S4.O12.D1, res:P14.S4.O12.L1) exist in their section files and in `label_index.tsv`.
