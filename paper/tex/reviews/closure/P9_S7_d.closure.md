# Closure report: P9_S7_d (Pass 4, 9 Dec 2026; replaces the Pass 3 report)

There was 1 Ledger remark before this pass (`res:P9.S7.R15.L17.Rem`, two items naming five Lean entry points) and there are 0 after.

The build `P9_S7_d_close4` succeeded at 69 pages, up from 53 in the referee-4 build (+16 pages). The log shows:
- 0 undefined control sequences;
- 0 multiply defined labels;
- 0 overfull boxes > 10pt;
- 0 `Missing character` lines.

The source file has 0 non-ASCII characters and pure CRLF line endings (1140/1140). The 60 undefined references all point to labels of other files that are present in `label_index.tsv`.

All 408 distinct Lean names used in `\Lean`/`\LeanRef` exist in `decls.sqlite`, and none of them is private. All 67 distinct `\cref` targets resolve, either locally or in `label_index.tsv`. The new labels `res:P9.S7.R15.L20`--`L33` are not in `label_index.tsv` and are defined once each.

The pre-edit copy and the edit script are in `build/scratch_close4_P9_S7_d/`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R15.L17.Rem | (a) Injectivity of the residue conjugate map alpha = (hw, am^T) at power-free fibres. Entry points: `GlobalTheory.T.fibre_power_free_conj_injective`, `PositivityTheory.HtPt.Cocp.tanpf_inj` (cone about 250), `PositivityTheory.HtPt.Ce.geompf_tan` (cone about 60). It enters through `GlobalTheory.T.fibre_curve_germ_powers` (own part about 40). | (4) | Written on the page. New definitions: items (e) conjugate maps, (g) curve families and (h) jets and tangential power-freeness. New lemmas: `L20` (Frobenius factorisations), `L26` (derivative vanishing on ker alpha), `L27` (geometric implies tangential power-freeness), `L28` (p-th power of the translation difference along a p-torsion jet), `L29` (first-order triviality by Artin--Schreier root extraction on a normal fibre), `L30` (formal expansion on the fibre), `L31` (tangential power-freeness implies injectivity), `L32` (fibrewise power-freeness implies injectivity) and `L33` (curve family of a formal germ system on a fibre curve). |
| res:P9.S7.R15.L17.Rem | (b) The conjugate filtration datum of a curve family, `GlobalTheory.T.family_hodge_lattice_data` (cone about 570). | (4) | Written on the page. New definitions: items (e) and (f), formal biextension isomorphisms. New lemmas: `L21` (duality and isotropy), `L22` (Hermitian action, formal isomorphisms, base change), `L23` (Frobenius equivariance and transport), `L24` (splitting over a local ring) and `L25` (conjugate filtration datum of a curve family). Step 3 of `L17` now constructs the datum by `L33`, then `L32`, then `L25`. The remark `L17.Rem` became a non-Ledger `[Note]`; `L8.Rem` and `L6` were updated. |

## CHANGED OR ADDED RESULTS

- `res:P9.S7.R15.L20`, added: *Frobenius factorisations of a formal biextension*, `\Origin{F}`, first root `GlobalTheory.T.multiplication_by_p_factors_frobenius`.
- `res:P9.S7.R15.L21`, added: *Duality and isotropy of the conjugate maps*, `\Origin{F}`, first root `GlobalTheory.T.alpha_beta_adjoint_exact`.
- `res:P9.S7.R15.L22`, added: *Hermitian action, formal isomorphisms, and base change*, `\Origin{F}`, first root `GlobalTheory.T.formal_hermitian_action_pairing`.
- `res:P9.S7.R15.L23`, added: *Frobenius equivariance and transport of the conjugate maps*, `\Origin{F}`, first root `GlobalTheory.T.alpha_equivariant_frobenius`.
- `res:P9.S7.R15.L24`, added: *Splitting of the conjugate sequence over a local ring*, `\Origin{F}`, first root `GlobalTheory.T.local_matrix_coprime_decomposition`.
- `res:P9.S7.R15.L25`, added: *Conjugate filtration datum of a curve family*, `\Origin{F}`, first root `GlobalTheory.T.family_hodge_lattice_data`.
- `res:P9.S7.R15.L26`, added: *Vanishing derivative on the kernel of the conjugate map*, `\Origin{F}`, first root `GlobalTheory.T.alpha_kernel_derivative_vanishes`.
- `res:P9.S7.R15.L27`, added: *Geometric power-freeness implies tangential power-freeness*, `\Origin{F}`, first root `GlobalTheory.T.geometric_to_tangent_power_free`.
- `res:P9.S7.R15.L28`, added: *The p-th power of the translation difference along a p-torsion jet*, `\Origin{F}`, first root `GlobalTheory.CompanionTheory.Ar.Coc.Pf.pfold`.
- `res:P9.S7.R15.L29`, added: *First-order triviality by extraction of p-th roots*, `\Origin{F}`, first root `PositivityTheory.HtPt.Qam.core_firstOrder`.
- `res:P9.S7.R15.L30`, added: *Formal expansion of functions on the fibre*, `\Origin{F}`, first root `GlobalTheory.T.formal_germ_jet_lift`.
- `res:P9.S7.R15.L31`, added: *Tangential power-freeness implies injectivity of the conjugate map*, `\Origin{F}`, first root `GlobalTheory.T.tangent_power_free_conj_injective`.
- `res:P9.S7.R15.L32`, added: *Injectivity of the conjugate map at fibrewise power-free points*, `\Origin{F}`, first root `GlobalTheory.T.fibre_power_free_conj_injective`.
- `res:P9.S7.R15.L33`, added: *Curve family of a formal germ system on a fibre curve*, `\Origin{F}`, first root `GlobalTheory.T.fibre_curve_germ_powers`.
- `res:P9.S7.R15.L17`, changed in the proof only. The Step 3 sentence that pointed to the Ledger is replaced by the construction via `L33`, `L32` and `L25`. The printed statement is unchanged.
- `res:P9.S7.R15.L17.Rem`, changed: the Ledger remark is now a non-Ledger `[Note]` that points to `L25`, `L33`, `L32` and `L26`--`L31`. The label is kept.
- `res:P9.S7.R15.L8.Rem`, changed: the "one exception ... Ledger" clause is removed, and the remark now cites `L13`--`L33`.
- `res:P9.S7.R15.L6`, changed: the remark now cites `L13`--`L33` and `L25`, and records that `L7`, `L8` and `L9` are all proved on the page.
- Also added: a definitions paragraph, *Conjugate maps, formal isomorphisms, curve families, and tangential power-freeness*. It holds items (e)--(h), continuing the list (a)--(d) that precedes `L13`, and is placed after `L16`.

## STILL OPEN

none

## INHERITED

none

## APPENDIX A REQUESTS

None are required. Four classical inputs are cited by name instead.
- **Krull's intersection theorem:** cited to Matsumura, *Commutative Ring Theory*, Section 8.
- **ker d = K^p for a function field over a perfect field (p-bases):** cited to Matsumura, Section 26, and also proved in the formalization (`GlobalTheory.CubeFib.exists_pow_eq_fractionRing_of_pderiv_eq_zero`).
- **Faithfully flat descent of sections:** proved in the formalization (`PositivityTheory.HtPt.Ce.desc_gen`).
- **Common algebraically closed overfield:** argued in one line through k tensor k'.

An optional request: a short Appendix A entry stating "for a field K finitely generated over a perfect field k of characteristic p, ker(d: K -> Omega_{K/k}) = K^p" would let `L30`(iii) cite Appendix A instead of Matsumura.

## REQUESTS TO OTHER FILES

- Generated index files (`P16_S13_c.tex`, `P16_S15.tex`, `reviews/ledger_index.md`, `reviews/label_index.tsv`). On regeneration:
  - add `res:P9.S7.R15.L20`--`L33`;
  - remove `res:P9.S7.R15.L17.Rem` from the open Ledger lists. The label is still defined, on a `[Note]` remark, so no reference dangles before regeneration.

## EDITORS' ITEMS

- **Numbering in the file.** The new lemmas `L20`--`L33` come before `L17` in the file, so their printed numbers fall between those of `L16` and `L17`. The label suffixes are not in file order (L16, L20--L33, L17, L18, ...). This is cosmetic, and the existing labels and the order of existing results are kept.
- **Restated notation.** The new definitions paragraph restates the notation `lin`, `bil` and pow^(1), pow^(2) because the earlier items (a)--(d) use only `L` and `bil`. An editor may wish to merge the two paragraphs.
