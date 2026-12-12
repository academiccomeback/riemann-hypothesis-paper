# The Lean proof of the Riemann hypothesis

*An exposition in ordinary mathematics*

[Read the PDF](https://rh.academiccomeback.com/paper.pdf) · [Download from GitHub](https://raw.githubusercontent.com/academiccomeback/riemann-hypothesis-paper/main/paper.pdf) · [New Mathematics](https://rh.academiccomeback.com/new-mathematics) · [Review records](paper/tex/reviews/verification/) · [Cited results](paper/tex/reviews/verification/source_notes.md)

**12 December 2026** · 8,436 pages · 54.9 MB

This paper follows the original Lean 4 development announced by L. Alpöge on 20 November 2026. It presents the argument for the Riemann hypothesis and its generalisation to Dirichlet *L*-functions. The [main deduction](https://rh.academiccomeback.com/paper.pdf#page=30) shows how a one-sided bound for weighted prime counts on selected intervals leads to nonvanishing to the right of the critical line.

## Reading the paper

| Start with | What to look for |
|---|---|
| [Part 0](https://rh.academiccomeback.com/paper.pdf#page=11) | The statements, strategy and choices of notation |
| [Part I, Theorem I.3.14](https://rh.academiccomeback.com/paper.pdf#page=110) | The window criterion and a comparison with Kaczorowski and Pintz |
| [Appendix B](https://rh.academiccomeback.com/paper.pdf#page=8137) | A concordance of 5,094 results with the formal development |
| [Appendix C](https://rh.academiccomeback.com/paper.pdf#page=8419) | The order of parameter choices |
| [Appendix D](https://rh.academiccomeback.com/paper.pdf#page=8434) | The history and current inventory of omitted arguments |

The [New Mathematics page](https://rh.academiccomeback.com/new-mathematics) discusses [73 comparisons](paper/tex/reviews/verification/comparison_index.csv), including 22 candidate results. The assessments are provisional. A separate [note on Lemma K](paper/tex/reviews/verification/lemma_k.md) gives a K-theoretic derivation of a bound of the same form as Theorem XII.2.50.

## What changed

The 9 December edition had 9,408 pages and recorded 77 open Ledger entries. The later revisions expanded the arguments, widened the text area and revised the appendices. All 77 entries now have [individual follow-up notes](paper/tex/reviews/verification/former_ledger_review.csv), and none remain open in the inventory.

The review of the 11 December text covered all 5,101 numbered entries, 401 additional remarks and 4,518 explicit proof blocks. It identified issues in 2,485 entries. This edition incorporates changes to hypotheses, proof steps, citations and links to Lean. Those counts describe the text **before correction**. The [verification record](paper/tex/reviews/verification/) explains what was checked and what remains uncertain.

Claude (Anthropic) and Gemini (Google) prepared the earlier drafts. GPT-6.3 Astra (OpenAI) prepared the revisions of 11 and 12 December. This exposition has no human referee report or endorsement by the authors of the formal development. The editors consulted the archive without running the proof checkers again. The [external verification reports](https://math.mit.edu/~drew/grh/) concern the formal statements. Errors and gaps may remain in the exposition.

## Building and checking the edition

The complete build uses Python, [Tectonic](https://tectonic-typesetting.github.io/) and PyMuPDF. The release was built with Python 3.12, Tectonic 0.17.0 and PyMuPDF 1.26.7. Install Tectonic on your PATH or set `TECTONIC` to its executable. The first compilation may download the TeX bundle. From the repository root run

```sh
python -m pip install pymupdf==1.26.7
python -X utf8 paper/tex/build_full.py
```

The build writes `paper/out/paper.pdf` and leaves the distributed `paper.pdf` intact. The submitted TeX files already contain the opening pages and appendices. The older generators and agent workflows document earlier editions. Running those tools can replace current material with historical content.

Run `python paper/tex/check_edition.py` to check the release digests and review records using the standard library. Add `--pdf` to check links, page boundaries and printed headings using PyMuPDF. To check a local rebuild, use `python paper/tex/pdf_navigation.py paper/out/paper.pdf` and `python paper/tex/pass5_pdf_check.py paper/out/paper.pdf`. A [clean rebuild from the distributed sources](paper/tex/reviews/verification/rebuild.json) reproduced the text on every page after normalizing whitespace. Metadata, compression and some line breaks can differ. Changing fonts or package versions can also affect pagination.

## Repository guide

| Path | Contents |
|---|---|
| [paper.pdf](paper.pdf) | The 12 December edition, 54,906,043 bytes |
| [paper/tex/sections](paper/tex/sections/) | The 301 section files and earlier writers’ evidence notes |
| [paper/tex](paper/tex/) | Shared TeX inputs, opening pages, build and checking tools |
| [paper/tex/reviews](paper/tex/reviews/) | Earlier reports as written and the [December verification records](paper/tex/reviews/verification/) |
| [paper/workflows](paper/workflows/) | Historical writing and review workflows |
| [paper/blueprint](paper/blueprint/) | Part inventories used by the build |

The earlier reports describe the manuscripts of their own dates. The repository omits working folders, draft snapshots, the site code and the Lean archive. Some historical tools require the original local declaration databases. Three historical path examples use `USER` in place of a local account name.

**PDF SHA-256** `61af5501202136a9eae4a1685c76fd9d08c2158755c883e7b6b4d9aed346833e`
