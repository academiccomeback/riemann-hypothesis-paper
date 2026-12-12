# Verification review

This review compares the 11 December manuscript with the supplied Lean development and the mathematical sources identified in the notes. The 12 December edition incorporates the changes. The result labels are stable identifiers in the source. For example, `res:P1.S3.R13` is printed as Theorem I.3.14.

**To inspect a finding**, download or clone the repository and open [register.html](register.html) locally. It works offline. Search for a printed number, label, page or text, then open the result's correction sites and relevant edits. Each result includes links to the exact lines of the revised statement and any explicit proofs on GitHub. For supplementary remarks choose **Both** under **Scope**. Searching for `Ledger 39` or another Ledger number includes both results and remarks automatically. Once the register is open, appending `#ledger=39` or `#entry=I.3.14` to its local address opens that record. All PDF links in the register point to the revised paper in the root of this checkout. GitHub's file viewer does not run the interactive register.

[Ten example findings](examples.md) · [Guide to the cited results](source_notes.md) · [Printed headings and pages](edition_pages.csv) · [TeX line ranges](source_map.csv) · [Full audit table](audit.csv) · [Changes in order](corrections.csv)

## Scope of the checks

| 11 December text | Entries | Passed assigned checks | Findings | Awaiting a first review |
|---|---:|---:|---:|---:|
| Numbered results | 5,101 | 2,727 | 2,374 | 0 |
| Additional remarks | 401 | 290 | 111 | 0 |
| All entries | 5,502 | 3,017 | 2,485 | 0 |

An entry can have both a statement issue and a proof issue. The review included 4,518 explicit proof blocks. Its depth varies by entry. The notes identify what was compared and which sources were used. A proof can pass its assigned check conditional on an earlier result. An issue can involve a sign, a hypothesis, a missing inference, a citation or an explanation of how the Lean source is used.

The [field comparison](repair_map.csv) covers all 2,918 flagged statement or proof fields. Of these, 2,827 changed in place after allowing for layout changes. The separate [individual readings](repair_checks/) cover 92 fields, including every case with no local change. A different part of the paper can supply the correction, for example a standing definition used in several proofs. The [shared edits](shared_repairs.json) and [original and replacement text](corrections.csv) provide further context. Replacements are sequential, so a later edit may change the wording of an earlier one.

The [coverage table](coverage.csv) and [original notes](audit.csv) retain the verdicts on the 11 December text. The earlier PDF is outside this repository. Page and line numbers in the original notes refer to that text. The [edition index](edition_pages.csv) gives the printed page for the 12 December PDF, including headings placed on the next page by the typesetter. The `latex_page` column preserves the label page emitted by TeX. The `page` column gives the page where the heading is visible. A separate [label check](edition_auxiliary.json) covers equations, tables, sections and other anchors.

### Finding a proof in the source

The [source map](source_map.csv) identifies the file, the lines of each statement and the lines of every proof assigned to it. Six entries have multiple proof blocks. A proof may follow an intervening remark. Empty proof ranges also occur, for example for definitions and arguments given inside a remark. The map records UTF-8 SHA-256 digests after line endings have been normalized to LF. The statement starts at the opening command and stops just before the closing command. The proof digest uses the contents of the assigned proof environments in order, excluding the optional heading and appending a newline after each block.

The checker reads all 301 published section files, checks the statement and proof digests and verifies that each explicit proof block is assigned exactly once. It checks the field comparison against these passages. One sentence inside Remark B.1 changed between the review copy and publication to record the date of the concordance. The checker verifies that change separately. The earlier digests can be compared across the two tables. The 11 December source is outside this repository.

## Follow-up readings

- [Former Ledger entries](former_ledger_review.csv) trace all 77 omissions recorded on 9 December. Of these, 54 kept their labels and 23 have [replacement passages](ledger_map.csv). The inventory in Appendix D contains no open items.
- [Frequently cited results](high_use_review.csv) cover the 31 flagged entries cited by at least 25 others. Fourteen of the second readings led to changes.
- [Citation checks](source_review.csv) record 167 cautions from the earlier edition. A [guide to the sources](source_notes.md) gives specific theorem numbers and links to the relevant pages of the revised paper. Sixty checks reached external evidence, 91 used internal support and 16 concerned historical references. The [URL checks](publication_links.csv) record access separately. Availability of a URL is insufficient to establish that a cited theorem applies.
- The [revised concordance](current_index.csv) covers 5,094 entries from the body through Appendix A. The [table readback](current_index_cells.csv), [Mathlib lookup](current_library.csv) and [pointer exceptions](exceptions.csv) concern location and identification of sources. The [record fields](literature_fields.csv), [projection checks](literature_projection.csv) and [adapters](literature_adapters.csv) give additional detail for Appendix B.3.
- The [explicit citation graph](current_proof_edges.csv) contains 15,410 distinct ordered pairs. A reference may identify notation, cite a hypothesis or give an application. After [186 documented exceptions](current_loops.csv), all remaining references put the cited entry first in the [reading order](reading_order.csv). See the [second reading of 55 sensitive cases](citation_order_review.csv) and the [review of references to clauses](clause_review.csv). This test cannot detect implicit circular reasoning or establish logical independence.

## Comparisons with earlier work

The [index of comparisons](comparison_index.csv) connects 73 entries on the New Mathematics page with 341 distinct passages. The 22 candidate results are provisional. The other entries cover 24 methods, 13 refinements, 8 adaptations, 4 formalizations and 2 questions of priority. The [Lean locations](comparison_declarations.csv) list the corresponding declaration names, archive files and lines. The `mode` column distinguishes a quoted excerpt from a reference to a declaration. The preparation checks matched both kinds of locator to the local archive index. The public checker verifies the cross-references without loading the archive.

[Remark I.3.15](https://rh.academiccomeback.com/paper.pdf#page=112) derives the window criterion from the oscillation theorem of Kaczorowski and Pintz. The proof in the archive takes a different route. For [Theorem II.2.45](https://rh.academiccomeback.com/paper.pdf#page=222), the [short-interval comparison](https://rh.academiccomeback.com/new-mathematics#short-interval-primes) derives the concrete norm-prime estimate from Thorner and Zaman. The [comparison for Lemma K](lemma_k.md) is a separate editorial note on Theorem XII.2.50. It derives a bound of the same shape from results on K-theory and group homology, including the small primes. The [New Mathematics page](https://rh.academiccomeback.com/new-mathematics) discusses further comparisons and the limits of the priority search.

## Hypotheses and alternative arguments

Two examples illustrate why counting the remaining omissions does not settle the validity of an argument.

- In [Remark VIII.2.49](https://rh.academiccomeback.com/paper.pdf#page=2754), the typed lattice clauses explicitly assume a local model. The revision supplies the separate proof of that hypothesis from localized integrality and identifies `Formalism.FourierDecayAlt.P.typed_local_model` in the archive.
- [Remark X.2.4](https://rh.academiccomeback.com/paper.pdf#page=4375) explains why a comparison with the full classical local Langlands correspondence would need an additional condition on inertia. The proof of Theorem G in the paper follows the other construction and does not appeal to this comparison.

## Limits and reproduction

These are AI-assisted editorial comparisons. The check that a passage changed does not establish the validity of the new argument. Selected changes received additional review. No independent reader has checked every revision. The editors did not compile the Lean archive or repeat any of the external kernel checks. For the formal development itself, see [Sutherland's report](https://math.mit.edu/~drew/grh/).

The [clean rebuild comparison](rebuild.json) covers a build from the 325 inputs in the repository and another from a standalone TeX export. Both reproduced the text on all 8,436 pages after whitespace normalization. Pages 3,897, 6,413 and 7,730 differed in spacing or line breaks. The table of contents, cross-reference file and outline agreed. The build from the repository inputs also reproduced all 54,329 internal and external link targets.

The [release record](edition.json), [PDF checks](edition_pdf.json) and [source digests](edition_sources.json) describe the public edition. Run `python paper/tex/check_edition.py --pdf` from the repository root with PyMuPDF installed. This checks file identity, coverage, the recorded order of proof citations, the heading locations and PDF navigation. The full editorial workflow also used local source indexes, earlier builds and comparison databases that are not included.
