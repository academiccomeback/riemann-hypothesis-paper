# Closure of Part 0 and Appendix A.1

Closing edit of 2026-11-23, in three rounds, for the stand-alone PDF (Part 0 and Appendix A.1; 81 pages after the third round). Files edited: `sections/P0_S1.tex`, `P0_S2_a.tex`,
`P0_S2_b.tex`, `P15_S1.tex` and their evidence files (section "CLOSING EDIT" appended to each). Nothing else was changed.
Scratch files, including copies of the eight files as they were before this edit, are in `build/scratch_closure_P0/`.

How an item was checked: **Lean** = the Lean source was read in this pass; **Part N** = compared with the written text of that Part
in `tex/sections`; **web** = a public page or an open copy of the work was read; **local** = a file of the project was read or counted.
What was done: confirmed (the sentence stays), corrected (the sentence was wrong and is replaced), rewritten (the sentence now asserts
only what is established and says what is deferred), applied, dismissed, or blueprint-only (the text is right; the design files need the change).

## 1. Items

### A. Unchecked items of the three audits, and claims about other Parts

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| A1 | audit a, R11 | The proof of the division link does not use the ninth property L_eta | Confirmed | Lean: `LinkDIVt`, `linkDIVt_of_bridge_kernel`, `linkDIVt_of_rowsT`, `linkDIVt_of_rowsF` (the proof begins by discarding that hypothesis); in `topDesWin` the L_eta instance is used only as an argument of the division link |
| A2 | audit a, R09 | Can a cuspidal representation lack an infinitesimal character, so that the Lean convention (n zeros) is used? | Rewritten: the convention is never applied; two pointers to the formal statements added | Lean: `GlobalTheory.ResW.IrrInfChar.main` (every cuspidal representation over a totally complex field has an infinitesimal character at every embedding), `CuspSub.HasInfChar.unique`, `hasInfChar_infChar_of_commute`, `CG.infChar` |
| A3 | audit b, R04 level 11 | "the rows of the table of Link N (Part XI)" | Corrected: Part XI has no table. The level now lists the data that exist (recorded lengths per prime; twist tuple, indices and congruence lengths per twisted place) | Part XI (no table found); R04a (5), (6) of the same file |
| A4 | audit c, R06 | Rows of the table of symbols for objects defined outside Section 2 | Six rows corrected (K_o(psi): sum over xi != 1, defined at level 1; nu; the two pairs of level primes; d_u; Sha^1; rc); the remark now lists the letter p and says that second meanings in other Parts were not examined | Sections 1 and 2 of Part 0; Lean for K_o (audit b) |
| A5 | audit c, R05.rem (ii) | Bost's normalisation of the Arakelov slope; "the supremum is attained" | Rewritten from the source: degree of a hermitian line bundle, degree of the determinant, normalised slope; the covolume form derived in one sentence. Attainment attributed to Stuhler and Grayson, said to be unused and not compared with them. The inequality mu_min <= mu <= mu_max is said to be immediate | web: Bost, Sem. Bourbaki exp. 795, Appendice A (scanned pages read); bibliographic data of Stuhler 1976 and Grayson 1984 |
| A6 | task | Theorems V and G point to unwritten Parts XII and X | Rewritten: "The proof is not given in this document"; the Part is named as not yet written; only the top level of the formal proof is described | Lean: `vwin_of_row`, `vwin_of_counts`, `JointWin`; `galoisLocalGlobalStrong_recParameter`, `galoisRepresentations_of_thetaLift`, `geoOne_holds`, `TLiftK` |
| A7 | audit b notes | Agreement of the two files of Section 2: window for s_g at C_0 = 0, inverse of c_LL, conventions of R04i, letter p | Corrected in P0_S2_a R01a (iv) (one exception, not two) and its closing paragraph; both files now say the same | The two files side by side; Lean roots of R01a re-read |
| A8 | audit a, section 4 | Addendum to Theorem C (n = c_psi 2^nu, gcd(N_psi, qd) = 1, t <= x^400, the stronger Sha bound) | Confirmed | Lean: `supplyChi`, `supplyOfAdm`, `supplyOfAdmOf`, `fieldChi`, `WinDatum`, `isChiField`; Part II, P2.S5.R09 |
| A9 | audit a, section 4 | One-sentence descriptions of admissible local maps, toral, tame, square-free, period data | Rewritten from the formal definitions; "spherical" defined; two notions named and said not to be written out (first round; both are now written out, see S1 and U1) | Lean: `LawsT`, `Tor`, `TmW`, `Sqf`, `GoodCusp`, `IsLocComp`, `PolarizedPair`, `LocBridge`, `Pst.Induces`, `CuspSub`, `HasInfChar`, `SmGL.IsSpherical` |
| A10 | audit a, section 4 | Outline of the links in R11 beyond the items audited | Confirmed; the remark now says with what the outline was compared | Lean: `LinkN_at`, `LinkIRR`, `DIVinN`, `LinkDIV_at`, `LinkG_at`, `LinkS`, `LinkGLOBAL`, `SmallLevelRankEq`, `topDesWin`; Parts III, VII, VIII, XI, XIII, XIV |
| A11 | audit a, section 4 | Definition of the Sha groups below the top level | Confirmed; definition completed in the text | Lean: `GS`, `QZ`, `Z1`, `H1`, `Sha1`, `locFam`, `shaLen`, `VVle` |
| A12 | audit a, section 4 | Library names in the Lean lines of A.1.1, A.1.2, A.1.4 | Confirmed: all fourteen names occur in the archive | local: search of the archive |
| A13 | audit a, R06/R09 proofs | Pointers to P12.S10.R02 and P10.S9.R01, targets absent | See A6 | design files: both entries exist; no section file |
| A14 | audit b, level 2 | What a "bundle" is; pointer to P14.S4.R15 | Corrected: P14.S4.R15 derives a record from points with linked bundles, row statements and family-free statements; an automorphic realisation is what Part XIV calls a bundle | Part XIV: P14.S4.R15, P14.S4.R16, P14.S2.R30ba |
| A15 | audit b, levels 7d, 10 | "scale set derived from the host supply"; "two passes and a wall condition" | Confirmed | Part XIV: P14.S3.R08, P14.S3.R09 |
| A16 | audit b, rule (v) | Eventual statements are closed on the class with eps_1 = 1 and the zero threshold | Confirmed | Lean: `validForConstructedPointClasses_eventuallyWorkingClass` |
| A17 | audit b, R03 | Sub-records named with pointers to Parts II and III | Confirmed as pointers; the definition says it is complete up to them | Parts II and III: P2.S5.R05, P3.S4.R02, R09, R12, R14, R15 |
| A18 | audit c, item 4 | Labels and titles of the references to other Parts | Confirmed: every target exists; ten are in unwritten Parts (P4.S7.R18, P9.S9.R11, P10.S1.R01, R02, R06, P10.S2.R01, P10.S9.R01, P12.S10.R02, A.3.2, A.3.5) and the text says so | design files and `tex/sections` (script `extrefs.py`) |
| A19 | own check | R04i.rem said the prime-sum estimate "is proved in Part XIII" | Corrected: Part XIII uses it and lists it in a Ledger remark; it is a theorem of the formalization and is not reconstructed | Part XIII: proof of P13.S4.R47.L7 and Ledger entry (3); Lean: `totalElementary_holds` and its users |
| A20 | own check | R11: the inputs of the record "follow from Appendix A together with" four theorems | Rewritten to what Part XIV states: five groups of hypotheses; three kinds of exceptions among the classical statements, one of them eight statements that Part XIV reports as unassigned | Part XIV: P14.S4.R16 (H1) to (H5), P14.S8 Step 4 and its Ledger remark |
| A21 | own check | R11: descriptions of Theorems K and X | Rewritten: marked as summaries of the plan; formal statements read at top level only | Lean: `ThetaIntegralsAgree`, `CovolumeBoundOfX` (top level) |
| A22 | own check | R11: "Every result of Parts I to XIV depends only on earlier results" | Rewritten: this is the plan; not checked | not checkable before Parts IV, V, IX, X, XII exist |
| A23 | own check | Appendix A.1, introduction: A.1.1 to A.1.4 "used in the last section of Part XIV", "in Parts III and XIV" | Corrected to the uses found | local: search of all section files |
| A24 | own check | R03 (a6): "Part II writes the thick set as its image in A" | Completed: Section 1 uses a third form; both are now stated | Section 1; Part II, P2.S5.R05 |
| A25 | own check | Good hosts before Theorem C | Rewritten as the seven conditions of Part II | Part II, P2.S5.R05a |
| A26 | own check | The symbol (y)_+ was used and not defined | Definition added (Section 1 and R01 (4)) | `macros.tex` |

### B. Remark P0.S1.R12 (a): the formalization

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| B1 | task; review R12-b | Placeholder "are to be inserted by the editors" | Replaced by the public facts, each with its source | web: the note and the MIT page; local: the archive |
| B2 | citation check 1 | "an AI system of Anthropic" | Removed: the note does not name Anthropic. Only what the note says is printed | web: note read in full (SHA-256 of the copy read: 3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d, identical to `paper/remark.pdf`) |
| B3 | task | Location, mirror, size, SHA-256 | Printed, attributed to the note (location) and to the page (the rest); the local copy has the same size and SHA-256 | web; local: 239,275,554 bytes, 9631b4f0...49c7fc |
| B4 | task | Toolchain and Mathlib version | Printed from the archive; the page's versions printed as the page's | local: `lean-toolchain`, `lake-manifest.json`; web |
| B5 | task | Who checked the build and what the page says | Printed as a list of seven results, with the page's qualifications (one module not deterministic; Comparator run on the first build with a stub; one run in progress), its caveat and its scope | web: page and `audit.log`, read on 2026-11-23 (page dated 23:45 UTC) |
| B6 | task | The axioms line | Printed verbatim from the page's log | web: `audit.log`, line for `riemannHypothesis` |
| B7 | task | "17.5 million lines" | "17,374,215 lines, about 17.4 million", said to be a count made for this text; third round: the text adds that the joint statement speaks of 17 million lines, and no longer says that no public source states a count | local count (audit a); web: the joint statement |
| B8 | task | Statement that this exposition did not compile or check the archive | Printed in (a) and (d) | |
| B9 | task, corrected in the third round | Statement of the Lean and Mathlib communities | First round: none mentioned (none had been found). Third round: the joint statement of the Lean FRO and the Mathlib Initiative exists and is now reported in a paragraph of its own (see the third round) | web: the page |
| B10 | citation check 2 | Ingredients named by the note | Rewritten as the names the note gives (including Weyl); the identification with known results is said to be our reading | web: note, list of steps |
| B11 | task | Quotation and Vandiver in (e) | Quotation kept (one phrase). The sentence on Vandiver now reports the note's item and marks the link to Theorem V as our reading | web: note |

### C. Citations

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| C1 | citation check 11 | Rosser and Schoenfeld, "inequality (3.6)" | "Corollary 1, (3.6)", valid for y > 1, full reference. The text says that Lean also proves pi(y) < 1.26 y/log y | citation report (secondary quotation of the primary); Lean (audit c) |
| C2 | citation check 22 | Widder, Chapter II, section 5 | "Theorem 5b", with the monotonic function to which it is applied | citation report (open copy) |
| C3 | citation check 21 | Landau 1905 | Title and pages added | citation report (bibliographic data; paper not read) |
| C4 | task | References for Landau-Page, Siegel, zero density in R12 (c) | Added: Davenport, Chapters 14 and 21; Montgomery and Vaughan, sections 11.1, 11.2; Gallagher 1970; Montgomery's Topics without a chapter number | web: tables of contents; Gallagher's bibliographic data |
| C5 | task; review m13 | Origin mark of A.1.5 | Changed from C to R; a sentence at the head of the proof says which part follows the formalization | Lean: `Formalism.LandauEq`, `Formalism.landauEq`, `Formalism.HC.Landau.landau_entire` |
| C6 | citation check 5, 12 | Bombieri; Bost | Full references added | citation report; web for Bost's appendix |

### D. Notes for the editors and unrepaired review items

| # | Source | What it was | Decision |
|---|---|---|---|
| D1 | P0_S1 evidence and review (G1), P0_S2_a evidence and review (E1) | Sha glyph missing | Already fixed in `macros.tex`; all builds have 0 missing characters |
| D2 | P0_S1 review R12-b | Placeholder | Applied (B1) |
| D3 | P0_S1 evidence, remark 4 | Attribution wording | Applied (B2) |
| D4 | P0_S1 evidence, remark 3 | README lists a joint statement of the Lean and Mathlib communities | First round: dismissed, because no such public statement had been found. Third round: reversed. The statement exists (blog of the Lean community, 21 November 2026) and is reported in R12 (a), see U4 |
| D5 | audit a, notes | X' and theta-variant in Part 0 against X_flat and theta in Part I | Applied for X': Part 0 now writes X_flat. The second letter stays (theta is the exponent of Theorem A) |
| D6 | audit a, notes | u is a class in Theorem B and a word elsewhere | Dismissed: declared in the remark on the table of symbols |
| D7 | audit a, notes | First Lean roots of Theorems A and B are not the printed statements | Dismissed: said after each theorem; R12 (b) reworded accordingly |
| D8 | P0_S2_a evidence, flag 2 | Notation differs from Part III | Dismissed for this file: the differences are stated where they matter. Harmonising is a decision for the whole paper |
| D9 | P0_S2_a evidence, flag 3 | Rule (ii) of the design sketch | Blueprint-only |
| D10 | P0_S2_a review E2 | Thresholds not bold in the second file | Already done (audit c) |
| D11 | audit c, remarks | Letter o for two numbers | Dismissed: declared in the remark on the table of symbols |
| D12 | P0_S2_b evidence and review | Rosser-Schoenfeld is not an entry of Appendix A | Blueprint-only: the remark cites it in full |
| D13 | P0_S2_b evidence and review | `totalElementary_holds` is a root of no unit | Blueprint-only: covered by the Ledger remark of Part XIII (A19) |
| D14 | P15_S1 evidence and review, m13 | Origin mark of A.1.5 | Applied (C5) |
| D15 | own check | Design title of P14.S4.R15 says "41 properties"; the written theorem has forty | Blueprint-only |

### E and F. Stand-alone reading and last pass

- Every reference to a result outside Part 0 and Appendix A.1 was read in the form "Part N, kind (title)"; each sentence names the Part and
  says in words what the result is. Sentences about Appendices A.2, A.3, B, C, D say "of the full paper" or "is to be".
- New paragraph "What this document contains" at the head of Section 1; the same statement at the head of Section 2 and of Appendix A.1.
- No word of the preparation process (editors, audit, chunk, blueprint) occurs in the printed text (search of the four files and of the PDF text).
- Lean identifiers in running text: none outside the Lean lines and the pointers "(formalized as ...)", with one exception made on purpose:
  remark R12 (a) prints file names, the command `#print axioms`, the three axiom names and one line of the public log.
- The joint build has no undefined reference to a label of Part 0 or of Appendix A.1.

### Changes to numbered statements

| Result | Change | Re-check |
|---|---|---|
| P0.S1.R05 (Theorem B) with (Z), P0.S1.R08 (b) | the letter X' is now X_flat; no change of content | notation only |
| P0.S1.R09 (Theorem G) | the parenthesis "(Part X)" removed from clause (3) | Lean: `Row0b`, `PropsB`, `AwayB`, `AboveB` |
| P0.S1.R11, P0.S1.R12 (remarks) | rewritten as described in A and B | see A1, A10, A20 to A22, B |
| P0.S2.R01 | pointers reworded; positive part defined | notation only |
| P0.S2.R01a | (iv): one exception; closing paragraph | Lean roots re-read; agrees with R04d, R04f, R04i |
| P0.S2.R03 (a6) | the two other forms of the thick set | Section 1, Part II |
| P0.S2.R04 | level 2 wording, (7e), level 11, Appendix C | A3, A14 |
| P0.S2.R04b, R04i, R05 | pointers only | |
| P0.S2.R04i.rem, R05.rem, R06 | A19, C1, A5, A4 | |
| A.1.5 | origin mark C to R; statement unchanged | Lean, C5 |

### Second round (same day)

| # | Request | What was done | How checked |
|---|---|---|---|
| S1 | Write out the law for inertial types before Theorem G | Done: Definition `res:P0.S1.R09.D1` (local Artin maps, global Artin maps, Weil-Deligne representations, the law), about 1.2 pages, origin F, with a Lean line; said to be repeated in Part X | Lean: `TypeLaw`, `IsLocalArtin`, `IsGlobalArtin`, `Weil`, `deg`, `ActsAs`, `WDRep`, `IsRegularChar`, `GLq.IsCusp` (with `res`, `InPar`), `Inflates`, and the small definitions they call |
| S2 | Write out the notions attached to admissible period data | Superseded by U1 of the third round, where they are written out. In the second round: NOT written: about four pages (six records, 171 lines; more than twenty derived definitions). The paragraph before Theorem G describes the datum and states the size; the sentence after the theorem and R12 (d) are reduced to these notions | Lean: `PropsB.above`, `AboveB`, `LocBridge`, `Pst.Induces`, `PeriodData`, `LocPrime`, the file of `IsCrysAt`, `IsdRAt`, `IsPstAt`, `IsJumpsAt`, `wdAt` read; `LocAinf`, `LocTied` measured only |
| S3 | Origin mark of A.1.4 | Changed from C to F: the printed proof follows the formalization and is not a reduction to a cited theorem | Lean: `sum_primesLE_log_div_le`, `Places.mertens`, `mertens_upper` read; `psi_le_three` per the writer's reading |
| S4 | "The supremum in mu_max is attained" | Deleted with its two references; nothing in the four files uses it | search of the four files |
| S5 | Refresh R12 (a) from the public page | Page fetched again on 24 November 2026, about 02:35 UTC: byte-identical to the copy of the first round (last update 23 November, 23:45 UTC; comparator run still in progress). The time of reading is now printed | web: page and log |
| S6 | Primary sources | Rosser and Schoenfeld read (archived copy of the Project Euclid PDF): p. 69, Corollary 1, (3.6), for 1 < x; p. 71, Theorem 12, (3.35), psi(x) < 1.03883 x for 0 < x. Both agree; the text now prints 1.03883 and (3.35). Landau 1905 read (Goettingen scan, pp. 527 to 538 in part): the theorem of its section 2 is for Dirichlet series with coefficients positive from some index on; the citation in A.1.5 now says so and names Widder's Theorem 5b as the form for integrals | web: the two papers |
| S7 | `% INSTALLMENT` comments | Added above 55 source lines (36, 10, 6, 3); printed text unchanged | text of the joint PDF identical before and after |

Changes to numbered statements in the second round: new Definition P0.S1.R09.D1; A.1.4 origin mark C to F (statement unchanged);
P0.S2.R05.rem (ii) loses the sentence on the attained supremum.

### Third round (same day)

| # | Request | What was done | How checked |
|---|---|---|---|
| U1 | Write out the period data of Theorem G | Done: a passage after the proof of Theorem G with Definitions `res:P0.S1.R09.D2` (systems of period rings: axioms (P1) to (P11); A_inf-structures: (A1) to (A6); Fontaine's rings as constructed in the formalization; the tie: (T1) to (T7)) and `res:P0.S1.R09.D3` (admissible period data; models; crystalline; de Rham; Hodge-Tate weights; B_st, D_pst and potentially semistable; the Weil-Deligne class), about four pages, origin F, each with a Lean line; conventions and choices of the Lean stated; marker `% INSTALLMENT` with the note on Part X | Lean: the six records `LocRings`, `PeriodData`, `LocPrime`, `LocAinf`, `LocTied`, `LocBridge` read in full; `Formalism.Per` and the constructions in `Reformulated.AutPerF`; `Pst.Induces`, `IsModel`, `repE`, `Dcris`, `DdR`, `IsCrys`, `IsdRE`, `FildR`, `multV`, `IsInduced`, `IsJumpsAt`, `Bst`, `actSt`, `phiSt`, `monSt`, `Dst`, `Dpst`, `IsPst`, `Letter`, `weilD`, `wdRep_spec`, `wdPst`, `wdAt`, `trivWD` with `WDRep.diag`, `diag_ρ`, `diag_N`; `BdRPlus.log` with `truncLog`, `eval_log` |
| U2 | Make the statement of Theorem G refer to it | Clause (3) now names the place w-bar, the datum at w-bar and Definition D3; "at the embeddings induced by the datum" | Lean: `PropsB.above`, `AboveB` |
| U3 | Remove the sentence "complete only up to", the item of R12 (d), entry 5 | Done | |
| U4 | Joint statement of the Lean FRO and the Mathlib Initiative | Read (page dated 21 November 2026, 13:55 UTC; read 24 November, about 02:50 UTC) and reported in R12 (a) in its own paragraph, compared sentence by sentence with the saved copy of the page: issuer and date; that it certifies statement and proof and calls four criteria satisfied (it refers for them to a text on the blog of the Xena project, which was not read; the text says so); its four points; one quotation of 13 words; its two remarks (formal proof of the checkers relative to set theory; checks on an inert export); it is silent on axioms and on Dirichlet L-functions, and the text says so. The sentence on the line count is corrected | web: the page |

### Numbered results whose statement was changed or added (all three rounds)

For the independent re-check. "Statement" includes the text of a remark.

| Result | Round | Change |
|---|---|---|
| P0.S1.R05 (Theorem B) and the conditions (Z) before it | 1 | letter X' replaced by X_flat |
| P0.S1.R08 (Theorem D), part (b) | 1 | letter X' replaced by X_flat |
| P0.S1.R09 (Theorem G) | 1, 3 | clause (3): parenthesis "(Part X)" removed (round 1); now refers to the place w-bar, to the datum at w-bar and to Definition D3, "embeddings induced by the datum" (round 3) |
| P0.S1.R09.D1 (new) | 2 | Local Artin maps and the law for inertial types |
| P0.S1.R09.D2 (new) | 3 | Period systems for l |
| P0.S1.R09.D3 (new) | 3 | Admissible period data; crystalline, de Rham, potentially semistable; Hodge-Tate weights; the Weil-Deligne class |
| P0.S1.R11 (remark) | 1 | rewritten: introduction, Master Theorem sentence, the record and its inputs, dependency diagram, last sentence |
| P0.S1.R12 (remark) | 1, 2, 3 | (a) to (f) rewritten (round 1); time of reading, cited works (round 2); joint statement, line count, item on period data removed (round 3) |
| P0.S2.R01 | 1 | (3): pointers reworded; (4): positive part defined; Appendix B sentence |
| P0.S2.R01a | 1 | (iv): one exception; closing paragraph |
| P0.S2.R03 | 1 | (a6): the two other forms of the thick set |
| P0.S2.R04 | 1 | preamble (Appendix C), level 2, (7e), level 11 |
| P0.S2.R04b | 1 | pointer for the Sha sum |
| P0.S2.R04i | 1 | opening sentence |
| P0.S2.R04i.rem | 1 | pointer to Part XIII corrected; Rosser-Schoenfeld citation |
| P0.S2.R05 | 1 | two pointers |
| P0.S2.R05.rem | 1, 2 | (ii): Bost's normalisation written out (round 1); sentence on the attained supremum deleted (round 2) |
| P0.S2.R06 (remark and table) | 1 | remark text; six rows; column widths |
| A.1.4 | 1, 2 | proof pointer and citation (round 1); origin mark C to F, sentence at the head of the proof, constant 1.03883 in the note (round 2); statement unchanged |
| A.1.5 | 1, 2 | origin mark C to R, sentence at the head of the proof, citations (round 1); Landau's theorem described as it is stated in the paper (round 2); statement unchanged |

How the list was made: every environment with a `res:` label in the four files (43 now, 40 before) was compared with the copy made before
the first round, the comment lines `% INSTALLMENT` ignored (`scratch_closure_P0/scripts/changed_results.py`). The 20 results above are
exactly those whose environment differs or is new; the other 23 are identical, character for character.

Text outside the numbered results that also changed (same comparison): in Section 1 the opening with the new paragraph "What this document
contains", the paragraphs that introduce the objects of the theorems, the conditions (Z) with the sentence on the letters after them, the
sentences "The statement is complete ..." and the proofs or proof pointers after the theorems (those of Theorems V and G rewritten), and the
unnumbered passage on period data; in Section 2 the opening sentence, one sentence after the second size record and the table after R06
(six rows, column widths); in Appendix A.1 the opening, the note after A.1.4, the heads of the proofs of A.1.4 and A.1.5 and the remark
after A.1.5 (label `rem:A15-compare`).

## 2. STILL NOT ESTABLISHED

Each entry gives the sentence as it now stands in the PDF (cross-references, which the PDF prints as numbers, are written out by name here;
"[...]" marks an omission). None of these is asserted as checked; each is stated in the text as deferred or unchecked.

Totals for section 1: 58 items of the first round (confirmed 9; corrected or rewritten 17; applied 23; dismissed with a reason 5;
blueprint-only 4), 7 requests of the second round (6 done, 1 answered with its size) and 4 of the third round (all done). In the
third round one dismissal of the first round (D4) and one item (B9) were reversed: the joint statement exists and is reported.

1. **The formalization was not compiled or checked for this text.** "In the preparation of this text the archive was not compiled and no
   proof checker was run on it; the source was read, and nothing more. Of the facts above, the size and the checksum of the archive, the two
   pinned versions and the number of files were compared with the copy used and agree with it. Everything else in the two reports above is
   given on the authority of the pages named." The two reports are the verification page of A. Sutherland (read again on 24 November 2026
   at about 02:35 UTC, unchanged since 23 November 23:45 UTC, one run still unfinished: "One run was reported as still in progress, a run
   from end to end of lake comparator (Lean v4.36.0), of which two stages had accepted and the last was running.") and the joint statement
   of the Lean FRO and the Mathlib Initiative of 21 November 2026, which the text reports in its own paragraph and which "speaks of the
   Riemann hypothesis only: it does not mention Dirichlet L-functions, and it does not mention axioms." For its four criteria the joint
   statement refers to "a text on the blog of the Xena project that was not read for the present document".
2. **Proofs of Theorems A, B, C, D.** They are in Parts I, II and XIV of the full paper, which are written but are not in this PDF.
   "Accordingly this document contains the statements of the six theorems A, B, C, D, V and G, but not their proofs."
3. **Proof of Theorem V.** "The proof is not given in this document. It belongs to Part XII, §10, of the full paper [...]; that Part was not
   yet written when this document was prepared. What was read of the formal proof for this document is its top level only. [...] The proofs
   of these statements were not traced."
4. **Proof of Theorem G.** "The proof is not given in this document. It belongs to Part X, §9, of the full paper [...], which was not yet
   written when this document was prepared. What was read of the formal proof for this document is its top level only [...]. The proofs of
   these two statements were not traced."
5. **Theorem G and the literature.** "Theorem G is not quoted from the literature, because its clauses (2) and (3) are stated for every
   admissible local map, a notion for which we know no reference, and no comparison with the published statements is made in this document."
6. **Theorems K and X.** "Parts IV and IX, to which Theorems K and X belong, were not yet written, and what is said about these two theorems
   below is a summary of the plan of the full paper: their formal statements were read at the top level only and were not unfolded."
7. **Classical inputs of the record.** "According to Part XIV they are classical theorems, to be cited in Appendix A of the full paper [...],
   with three exceptions: Theorem G and consequences of it; a statement joining CM periods with Hecke L-values, proved in Part XIII; and eight
   statements which are proved in the formalization but which Part XIV, in a Ledger remark, reports as neither assigned to a published theorem
   nor proved in a numbered result of the full paper". And: "For them Part XIV of the full paper reports that the assignment to published
   theorems was made from the formal statements, not by comparing each of them with the publication, and that eight are not assigned at all."
8. **The estimate for a sum over primes (remark after the second size record).** "The following estimate is a theorem of the formalization
   [...]. Its proof is not reproduced in this document, and it is not reconstructed in the full paper either: Part XIII uses it [...] and
   lists the recursion sum in a Ledger remark among the steps taken from the formalization."
9. **Order of the full paper.** "The full paper is planned so that every result of Parts I to XIV depends only on earlier results or on
    Appendix A, the only forward references being those of this Introduction. For this document that was not checked: it cannot be checked
    before Parts IV, V, IX, X and XII are written."
10. **Cited works.** "For the classical statements of Appendix A.1 and for the other works cited in this document, what was confirmed is the
    bibliographic data and the place cited (chapter, section or numbered statement), from tables of contents, review pages and open copies;
    the statements were not compared word for word with the sources. The exceptions are these. The two inequalities of Rosser and Schoenfeld
    cited in Proposition A.1.4 and in the remark on the second size record, the theorem of Widder's book cited in Theorem A.1.5 and the
    definitions of Bost cited in the remark on the normalisation of slopes were read in the works themselves and agree with the text.
    Landau's paper of 1905, cited in Theorem A.1.5, was read in its §2: its theorem is stated for Dirichlet series with coefficients that are
    positive from some index on, and the form for integrals used here is the one of Widder's book, as is said at the citation. For the
    chapter of Apostol's book cited in Theorem A.1.1 only a secondary source could be read, and the chapters of Davenport's book were
    confirmed in its second edition."
11. **References for the analytic inputs of Part II.** "The statements actually used are those of Appendix A.2 of the full paper, which is
    not part of this document; they were not compared with these references for this document."
12. **Reading of the author's note.** "We take these names to refer to known results and techniques; this is our reading of the note, which
    was not compared with the formalization step by step." And, for Vandiver: "we read this item as referring to the statement that is here
    Theorem V".
13. **Letters with two meanings outside Part 0.** "Whether further letters have second meanings in the other Parts was not examined for this
    document."
14. **Effectivity.** "Whether the thresholds x_1, x_0 and the constants of Theorems B, C and D are effectively computable was not determined
    in the preparation of this text, which makes no statement about it."

## 3. Final build

`python build_section.py sections/P0_S1.tex sections/P0_S2_a.tex sections/P0_S2_b.tex sections/P15_S1.tex --name Part0_check`

```
OK  Part0_check  pages=81  pdf=E:\Riemann Hypothesis\paper\tex\build\Part0_check\main.pdf
  undefined references (expected for other sections): 125 | undefined control sequences: 0 | multiply defined labels: 0  | overfull boxes > 10pt: 1 (max 10pt)
```

All 125 undefined references are to results of Parts I to XIV and of Appendix A.3. Single builds: P0_S1 32 pages, P0_S2_a 19, P0_S2_b 24,
P15_S1 7; each with 0 undefined control sequences. (The joint build had 74 pages after the first round and 76 after the second.) The one overfull box (10.2 pt, R04d) was there before this edit.

## For the user's decision

1. Remark R12 (a) prints the three axiom names, a command and one log line in typewriter type; this is the only place where Lean
   identifiers stand in running text.
2. The public verification page was still being updated (one run unfinished). Paragraph (a) gives the time at which each page was read
   and should be refreshed before release.
3. Theorem X is called Theorem L3 in the plan of Part IX; one of the two names should go.
4. Blueprint-only corrections D9, D12, D13, D15 are not applied anywhere yet.
5. Every source line that is true only for this installment carries the comment `% INSTALLMENT` above it (57 plain markers, and one
   marker with a note above the passage on period data, which repeats Part X).
6. The new definitions D2 and D3 fix by choice a model, a system of roots of l and a semisimplification, as the formalization does; that the
   Weil-Deligne class does not depend on these choices is not stated in Part 0.
