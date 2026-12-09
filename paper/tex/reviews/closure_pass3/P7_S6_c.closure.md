# Closure report (Pass 3): P7_S6_c (unit P7.S6.R15)

File: `paper/tex/sections/P7_S6_c.tex`. Build `--name P7_S6_c_close3`: OK, 36 pages (was 24; +12 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` matches in `main.log`, 1 overfull box > 10pt (pre-existing 14pt box from Pass 2; 0 new overfull boxes > 10pt), 0 raw non-ASCII characters, pure LF line endings; all 135 undefined references point to labels of other files listed in `label_index.tsv`. Ledger remarks: 1 before (3 items), 0 after (`res:P7.S6.R15.Ledger` converted to a brief non-Ledger `[Note]` remark preserving its label for cross-file references from Part XIV).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S6.R15.Ledger | (1) standard tied symmetric column forms and lower-map tie (`colsTiedSym_std`, dom 417; `lowerMap_tie`, dom 2 / 46 lines) | (4) real argument | closed: new lemmas `res:P7.S6.R15.L13` (period ties `period_conj`), `res:P7.S6.R15.L15` (word-by-word standard tied symmetric forms `formsTiedSym_std`), `res:P7.S6.R15.L16` (lower-map tie `lowerMap_tie`/`lowerMap_std`), and `res:P7.S6.R15.L17` (full system assembly `colsTiedSym_std`); proof of `res:P7.S6.R15` (i), (iii), (v) updated; parenthetical Ledger reference dropped from `res:P7.S6.R15.L10` |
| res:P7.S6.R15.Ledger | (2) standard symmetric twisted columns at primes (`colsTwPTiedS_std`, dom 281; used only for twisted period ties in (iv)) | (4) real argument | closed for `P7.S6.R15` (iv): new lemma `res:P7.S6.R15.L13` (`period_conj`, dom 7) constructs the period tie $\varpi_{u,\mu}$ directly for every word $u$ and every tuple $\mu$ (matching the `ptE.per` field of `colsTwPTiedS_std`); proof of `res:P7.S6.R15` (iv) updated and route comparison recorded in `rem:P7.S6.R15.cmp` (3) |
| res:P7.S6.R15.Ledger | (3) coordinates for the twisted point maps (`lowerTieTwAt_all`, dom 69: `ptT_forms_built` and `pendTw_exists`) | (4) real argument | closed: new lemma `res:P7.S6.R15.L14` (weight interlacing and equal shifts via `trueWeights_built`, $\mathrm{Pt}_{u,\mu}(\mathrm{Fi}_m)\subseteq\mathrm{pt}_C$ via `exists_image` and `BranchFormula.integrality`, and local coordinate system satisfying (C1)–(C3) via `isLocBasis_snoc`, `rhoVr_brAt_eq_brStd`, `mem_locW_delAtr_iff`, `mem_locW_hlat_iff`, `FormDescent.desc`); proof of `res:P7.S6.R15` (ii) updated |

## CHANGED OR ADDED RESULTS

- `res:P7.S6.R15.L10` — changed: removed the parenthetical cross-reference `(this is item~(1)(c) of \cref{res:P7.S6.R15.Ledger})`; mathematical statement unchanged.
- `res:P7.S6.R15.L13` — added: existence of the $\C$-antilinear period tie $\varpi_{u,\mu}\colon M_t(\Pi(u,\mu))\xrightarrow{\sim}\mathrm{pt}_C(u,\mu)\subseteq W(u,\mu)$ and positivity of $\langle\ ,\ \rangle_\Pi$ on $\mathrm{pt}_C(u,\mu)$ at column data for every word $u$ and every tuple $\mu$ (`GlobalTheory.Mem.Col2.PerConj.period_conj`).
- `res:P7.S6.R15.L14` — added: twisted point-map inclusion $\mathrm{Pt}_{u,\mu}(\mathrm{Fi}_m(u,\mu))\subseteq\mathrm{pt}_C(u,\mu)$, weight interlacing with equal determinant shifts, and integral coordinate system with standard branching maps satisfying (C1), (C2), and (C3) as an equivalence (`GlobalTheory.PerQ.lowerTieTwAt_all`).
- `res:P7.S6.R15.L15` — added: word-by-word standard tied symmetric column forms (`StdF`, `StdLvC`) at column data with shared character-compatible type-prime datum $G$ and explicit step-$0$/step-$m$ level-character shapes (`GlobalTheory.Mem.FormSym.formsTiedSym_std`).
- `res:P7.S6.R15.L16` — added: lower-map tie (`LowerMapTieS`) and invertibility of $b_Z(u,z_0)$ for standard tied symmetric column forms (`GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie`).
- `res:P7.S6.R15.L17` — added: assembly of a full system of tied symmetric column forms (`ColsTiedSym`) with standard word forms at column data (`GlobalTheory.Mem.Col2.TC.colsTiedSym_std`).
- `res:P7.S6.R15` — changed (proof updated, statement unchanged): (i) now cites `L15`, `L16`, `L17`; (ii) cites `L14`; (iii) and (iv) cite `L13`; (v) cites `L15`, `L17`; all internal citations to `res:P7.S6.R15.Ledger` removed.
- `res:P7.S6.R15.Ledger` — changed: converted from a `[Ledger]` remark to a brief non-Ledger `[Note]` remark recording closure via `L13`–`L17` while retaining the label for cross-references from Part XIV.
- `rem:P7.S6.R15.cmp` — changed: item (3) extended to record that the formalization routes (iv) through `colsTwPTiedS_std` whose period-tie field is `period_conj` (`L13`), so the norm choice and tied tuple datum are not needed on the page.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add `res:P7.S6.R15.L13`, `res:P7.S6.R15.L14`, `res:P7.S6.R15.L15`, `res:P7.S6.R15.L16`, `res:P7.S6.R15.L17` (placed after `L12` and before `res:P7.S6.R15`), and update the entry for `res:P7.S6.R15.Ledger` from title `Ledger` to `Note`.
- `P16_S15.tex` (Appendix D ledger table): remove `res:P7.S6.R15.Ledger` (0 open Ledger items remain in `P7_S6_c.tex`).
- `P14_S2_c.tex` (`rem:P14.S2.R26.L2.ledger`, lines 162, 164): update its reference from `res:P7.S6.R15.Ledger`~(1) to `res:P7.S6.R15.L17`; note that `GlobalTheory.Mem.Col2.TC.colsTwPTiedS_std` (old item~(2), dom 281) is not needed in `P7_S6_c.tex` and remains open there if needed for `P14.S2.R26.L2`.
- `P14_S2_h.tex` (lines 258, 337, `rem:P14.S2.R30.ledger`~(2)): `colsTiedSym_std` is now proved in `res:P7.S6.R15.L17`, so those references to `res:P7.S6.R15.Ledger`~(1) can cite `res:P7.S6.R15.L17` directly.
- `P14_S2_i.tex` (lines 370, 384): references to `res:P7.S6.R15.Ledger`~(1)(c) (lower-map tie `LowerMapTieS`) can now cite `res:P7.S6.R15.L16` (and `res:P7.S6.R15.L10`).
- `P14_S4_f.tex` (`res:P14.S4.W11.ledger`, line 335): update the parenthetical "(the arguments left open in the proof of that theorem are listed in \cref{res:P7.S6.R15.Ledger})" since `res:P7.S6.R15` is now proved in full.
- Carried forward from Pass 1/Pass 2: `P7_S6_b.tex` (`res:P7.S6.R12.Ledger` item (5) can cite `res:P7.S6.R15.L8`), `P5_S2_b.tex` (optional: `res:P5.S2.R28` raising map identification in `L7`).

## EDITORS' ITEMS

none (all Pass 1 editors' items were resolved or dismissed in Pass 1; no Pass 2 or Pass 3 editors' items).
