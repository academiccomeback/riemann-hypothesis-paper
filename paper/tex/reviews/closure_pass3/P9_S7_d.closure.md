# Closure report: P9_S7_d (Pass 3, units P9.S7.R14--R16)

Ledger remarks: 2 before (`res:P9.S7.R15.L7.Rem` and `res:P9.S7.R15.L8.Rem`, 4 items total), 0 after. Build `P9_S7_d_close3`: 50 pages (was 32 after Pass 2 + Referee 2; +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 0 `Missing character` lines in `main.log`, 0 non-ASCII characters, pure CRLF line endings; 60 undefined references, all to labels of other files present in `label_index.tsv`. All 366 Lean names (287 unique) used in `\Lean`/`\LeanRef` exist in `decls.sqlite`, and all 127 `\cref` targets (52 unique) resolve locally or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R15.L7.Rem | Boundary Hodge--Gram determinant bounds (`GlobalTheory.T.hodge_gram_bound_near_boundary`, `exists_logPeriods_isRiem`, `logPeriods_subframe_det_bounds`, `ImTauBounds.cond`) | (4) | Written as `res:P9.S7.R15.L10`--`L12` (with boundary-chart and logarithmic-period definitions) before `res:P9.S7.R15.L7`; Step 3 of `res:P9.S7.R15.L7` updated to invoke `ChartFamily.exists_model_chart` and `res:P9.S7.R15.L12`; `res:P9.S7.R15.L7.Rem` converted to a 1-sentence non-Ledger `[Note]` remark (label preserved for generated `P16_S13_c.tex`). |
| res:P9.S7.R15.L8.Rem | (a) Construction and stalkwise $\cO_E$-freeness of the Hodge lattice $\mathcal{H}$ (`germ_system_height_free`, `hodge_free_every_stalk`, `primitive_derivation_pairing`, `exists_free_basis_of_kernel_rank_le_norm_valuation`, `model_fibres_power_free`) | (4) | Written as `res:P9.S7.R15.L13`--`L15` and Steps 1--2 of `res:P9.S7.R15.L17` (with formal-biextension, germ-system, and Hodge-lattice definitions) before `res:P9.S7.R15.L8`. |
| res:P9.S7.R15.L8.Rem | (b) Numerical triviality of $\det(\mathcal{H}_\sigma)$ on special-fibre curves (`split_hermitian_generators_exist`, `hodge_lattice_dvr_degree`, `valuation_bounded_frame`, `eigen_line_p_adic_bound`) | (4) | Written as `res:P9.S7.R15.L16` and Step 3 of `res:P9.S7.R15.L17` (with abstract-curve and conjugate-filtration definitions) before `res:P9.S7.R15.L8`; Steps 1--2 of `res:P9.S7.R15.L8` updated to invoke `res:P9.S7.R15.L17`. |
| res:P9.S7.R15.L8.Rem | (c) Uniform CM-type constant $\gamma_{\mathrm{cm}}$ and DVR specialization comparison (`valuation_lattice_matrix_reduction`, `cm_type_valuation_embedding`, `CPoint.value_at_point`, `residue_hodge_lattice_adapted_basis`) | (4) | Written as `res:P9.S7.R15.L18`--`L19` (with polynomial-lattice and adapted-basis definitions) before `res:P9.S7.R15.L8`, and full specialization/comparison proof written in Step 3 of `res:P9.S7.R15.L8`; `res:P9.S7.R15.L8.Rem` converted to a 1-sentence non-Ledger `[Note]` remark (label preserved for generated `P16_S13_c.tex`) and `res:P9.S7.R15.L6` updated. |

## CHANGED OR ADDED RESULTS

- `res:P9.S7.R15.L10` — added (lemma *Logarithmic period family on a boundary chart*, `\Origin{F}`, first root `GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem`).
- `res:P9.S7.R15.L11` — added (lemma *Siegel period trivialisation and subframe determinant bounds*, `\Origin{F}`, first root `GlobalTheory.CompanionTheory.Ar.Flat.logPeriods_subframe_det_bounds`).
- `res:P9.S7.R15.L12` — added (lemma *Boundary Hodge--Gram determinant bounds*, `\Origin{F}`, first root `GlobalTheory.T.hodge_gram_bound_near_boundary`).
- `res:P9.S7.R15.L7` — changed (proof Step 3 updated to cite `ChartFamily.exists_model_chart` and `res:P9.S7.R15.L12`; printed statement unchanged).
- `res:P9.S7.R15.L7.Rem` — changed (former Ledger remark converted to a 1-sentence non-Ledger `[Note]` remark pointing to `res:P9.S7.R15.L10`--`L12`).
- `res:P9.S7.R15.L13` — added (lemma *Primitive-element and derivation divisibility for finite Hopf algebras in characteristic $p$*, `\Origin{F}`, first root `GlobalTheory.T.primitive_derivation_pairing`).
- `res:P9.S7.R15.L14` — added (lemma *Freeness criterion for $\cO_E$-representations in characteristic $p$*, `\Origin{F}`, first root `GlobalTheory.T.exists_free_basis_of_kernel_rank_le_norm_valuation`).
- `res:P9.S7.R15.L15` — added (lemma *Stalkwise $\cO_E$-freeness of formal germ systems*, `\Origin{F}`, first root `GlobalTheory.T.germ_system_height_free`).
- `res:P9.S7.R15.L16` — added (lemma *Degree vanishing of eigen-quotients on characteristic-$p$ curves*, `\Origin{F}`, first root `GlobalTheory.T.split_hermitian_generators_exist`).
- `res:P9.S7.R15.L17` — added (lemma *Existence and special-fibre numerical triviality of the Hodge lattice*, `\Origin{F}`, first root `GlobalTheory.T.eigen_line_p_adic_bound`).
- `res:P9.S7.R15.L18` — added (lemma *Herbrand relative-length determinant identity for filtrations of valuation lattices*, `\Origin{F}`, first root `GlobalTheory.T.valuation_lattice_matrix_reduction`).
- `res:P9.S7.R15.L19` — added (lemma *Uniform CM-type constant for Hodge lattices over a valuation ring*, `\Origin{F}`, first root `GlobalTheory.T.cm_type_valuation_embedding`).
- `res:P9.S7.R15.L8` — changed (proof Steps 1--3 rewritten to invoke `res:P9.S7.R15.L17` and `res:P9.S7.R15.L19` and write out the DVR specialization/comparison argument of `CPoint.value_at_point`; printed statement unchanged).
- `res:P9.S7.R15.L8.Rem` — changed (former Ledger remark converted to a 1-sentence non-Ledger `[Note]` remark pointing to `res:P9.S7.R15.L13`--`L19` and Step 3).
- `res:P9.S7.R15.L6` — changed (updated cross-reference remark to record that all three subsystems `L7`--`L9`, supported by `L10`--`L19`, are proved on the page).

## STILL OPEN

none

## APPENDIX A REQUESTS

none (all classical ingredients used in Pass 3 are already in Appendix A: `res:A.9.1`, `res:A.9.2`, `res:A.9.26`, `res:A.9.28`; note Pass 1/2 requests 1--2 for integral toroidal compactifications and complex uniformisation of PEL moduli remain on record from earlier passes, while request 3 was merged as `res:A.9.16`).

## REQUESTS TO OTHER FILES

- `P9_S6_c.tex` (`res:P9.S6.R11.Rem`, item (ii)): the boundary Hodge--Gram estimate `GlobalTheory.T.hodge_gram_bound_near_boundary` referenced there is now proved in `res:P9.S7.R15.L10`--`L12` (`P9_S7_d.tex`); item (ii) of `res:P9.S6.R11.Rem` can be closed by citing `\cref{res:P9.S7.R15.L12}`.
- Generated index files (`P16_S13_c.tex`, `P16_S15.tex`, `reviews/ledger_index.md`, `reviews/label_index.tsv`): on regeneration, add `res:P9.S7.R15.L10`--`L19` and remove `res:P9.S7.R15.L7.Rem` and `res:P9.S7.R15.L8.Rem` from open Ledger lists (both labels remain defined in `P9_S7_d.tex` on 1-sentence `[Note]` remarks so zero dangling references occur before regeneration).

## EDITORS' ITEMS

none
