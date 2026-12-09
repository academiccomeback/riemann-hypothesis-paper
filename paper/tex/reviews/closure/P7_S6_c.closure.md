# Closure report (fourth pass, 9 Dec 2026): P7_S6_c (unit P7.S6.R15)

File: `paper/tex/sections/P7_S6_c.tex` (backup before this pass: `paper/tex/build/scratch_close4_P7_S6_c/P7_S6_c.before_pass4.tex`). Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex" --name P7_S6_c_close4`: OK, 54 pages (was 37; +17 pages), 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (pre-existing, 14pt); all 47 distinct undefined references are labels of other files listed in `reviews/label_index.tsv`. ASCII only, LF line endings. All 143 Lean names in the new `\Lean`/`\LeanRef` entries exist in the declaration index. Ledger remarks: 1 before, 1 after (`res:P7.S6.R15.Ledger`, reduced from 18 named entry points to 4). Evidence appended to `sections/P7_S6_c.evidence.md` under "CLOSURE (fourth pass, 9 Dec 2026)".

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P7.S6.R15.Ledger | (1) `TC.exists_level_projections` | (4) real argument | written: `res:P7.S6.R15.L18` |
| res:P7.S6.R15.Ledger | (1) `TC.til_ties` | (4) real argument | written: `res:P7.S6.R15.L30` |
| res:P7.S6.R15.Ledger | (1) `MemChart.chart_of` / `exists_charts` | (1) written elsewhere | `res:P14.S2.R26.L14` cited; closing difference written in `res:P7.S6.R15.L26` |
| res:P7.S6.R15.Ledger | (1) `LevFun.fvTieG` | (4) real argument | written: `res:P7.S6.R15.L20` |
| res:P7.S6.R15.Ledger | (1) `TC.GLev0.glev_zero` | (4) real argument | written: `res:P7.S6.R15.L28` |
| res:P7.S6.R15.Ledger | (1) `Reside.swapLaws` (with `TC.charts_funKilled`) | (4) real argument | written: `res:P7.S6.R15.L19` |
| res:P7.S6.R15.Ledger | (1) `TC.clsP_tie` | (3) routine | written: `res:P7.S6.R15.L29` (argument of L21 and of `res:P14.S2.R26.L14` on the last space; norms by pointer) |
| res:P7.S6.R15.Ledger | (1) `ChartLevel.chart_gLevH` | (4) real argument | written: `res:P7.S6.R15.L27` |
| res:P7.S6.R15.Ledger | (1) `DnAdel.move_down_adelic` | (4) real argument | written: `res:P7.S6.R15.L25` |
| res:P7.S6.R15.Ledger | (1) `DiaChart.dilTied` | (4) real argument | written: `res:P7.S6.R15.L22` (mechanism) and `res:P7.S6.R15.L23` |
| res:P7.S6.R15.Ledger | (1) `TC.val_tied` | (4) real argument | written: `res:P7.S6.R15.L21` |
| res:P7.S6.R15.Ledger | (2) `TC.hermColsCh_of_forms` | (4) real argument | written: `res:P7.S6.R15.L31` |
| res:P7.S6.R15.Ledger | (1) `UpChart.upNatTie` | (4) real argument | written: `res:P7.S6.R15.L24` |
| res:P7.S6.R15.Ledger | (1) `DnMove.dnNatTieG_cols` | (4) real argument | written: `res:P7.S6.R15.L25` |
| res:P7.S6.R15.Ledger | (1) `TC.levels_top_row_sym` | (6) still open | kept in the Ledger with entry points |
| res:P7.S6.R15.Ledger | (1) `OneLevel.stepBefore_oneLevel` | (6) still open | kept in the Ledger (orbit part already written in L15, open part `OneLevel.exists_gLevH`) |
| res:P7.S6.R15.Ledger | (2) `TC.herm_rest_tied` | (6) still open | kept in the Ledger |
| res:P7.S6.R15.Ledger | (2) `TC.hermitian_data_at_level_prime` | (6) still open | kept in the Ledger |
| res:P7.S6.R15.Ledger | run 2: (1) `OneLevel.stepBefore_oneLevel` | (4) real argument | written: notation paragraph, `res:P7.S6.R15.L32`, `res:P7.S6.R15.L34` (a) (see `P7_S6_c.closure.run2.md`) |
| res:P7.S6.R15.Ledger | run 2: (1) `TC.levels_top_row_sym` | (4) real argument | written: `res:P7.S6.R15.L33`, `res:P7.S6.R15.L34` (b)-(d) |
| res:P7.S6.R15.Ledger | run 2: (2) `TC.herm_rest_tied` | (4) real argument | written: `res:P7.S6.R15.L35` |
| res:P7.S6.R15.Ledger | run 2: (2) `TC.hermitian_data_at_level_prime` | (4) real argument | written: `res:P7.S6.R15.L36`, `res:P7.S6.R15.L37`; no open entry point remains, label kept on a pointer remark |

## CHANGED OR ADDED RESULTS

- Added `res:P7.S6.R15.L18` (local quotient maps at T), `L19` (pi_u-annihilated local functionals on charts), `L20` (chart functional and residue field at T), `L21` (forms, rationality and lattices on charts), `L22` (moving a represented point inside a chart), `L23` (diamond operators on charts), `L24` (upward naturality), `L25` (downward naturality), `L26` (reading chart families at the reference label), `L27` (type-prime level structures on charts), `L28` (type-prime congruence datum at step 0), `L29` (class tie on the last space), `L30` (point tie along z0), `L31` (hermitian column choices carried by the forms), with a Setting paragraph before L18. All placed before `res:P7.S6.R15.L15`.
- Changed proof of `res:P7.S6.R15.L15`: cites L18-L30 in place of the corresponding pointers; states that the symmetric levels at steps m-1, m and on the last space remain open (Ledger (1)).
- Changed proof of `res:P7.S6.R15.L17`: Step 1 is L31; Steps 2-3 remain open (Ledger (2)).
- Rewrote `res:P7.S6.R15.Ledger` (label kept): written entry points removed, 4 remain.
- No statement of Part 0, Part I, `res:P7.S6.R15`, or L1-L17 changed.

## STILL OPEN

- `res:P7.S6.R15.Ledger` (1): symmetric congruence levels at steps m-1, m and on the last space (`GlobalTheory.Mem.Col2.OneLevel.stepBefore_oneLevel`, dom 27, open part `OneLevel.exists_gLevH`; `GlobalTheory.Mem.Col2.TC.levels_top_row_sym`, dom 36). The missing argument identifies the column level groups of I at these steps with the symmetric pattern groups (`JSymG`, index order `posSym`) and their characters with `lamSym`.
- `res:P7.S6.R15.Ledger` (2): level-prime hermitian data and the remaining ties of L17 (`GlobalTheory.Mem.Col2.TC.hermitian_data_at_level_prime`, dom 136, cone 1918 lines; `GlobalTheory.Mem.Col2.TC.herm_rest_tied`, dom 63, cone 1486 lines).

## INHERITED

None. The new lemmas use `res:P14.S2.R26.L14` (reading chart families), `res:P14.S2.R31b.L1` and `res:P14.S2.R31b.L5` (column inputs, laws, coupling cosets), `res:P14.S2.R30ba.D4` (column level families) and `res:P14.S4.O12.D1` (definitions); none of these is an open upstream item used as a black box beyond its statement.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `P14_S2_c.tex`, `res:P14.S2.R26.L14`: the statement is for i < m, while Step 2 of its proof (and the Lean `MemChart.exists_charts`) covers the reference label for every i <= m, with standard class points and singleton chart sets at i in {0, m}; `res:P7.S6.R15.L26` relies on that. Please state the i <= m case at the reference label (or add a corollary).
- `reviews/label_index.tsv`: add `res:P7.S6.R15.L18` to `res:P7.S6.R15.L31` (lemma titles as in the CHANGED OR ADDED list).
- `P16_S15` (Appendix D ledger table): update the row of `res:P7.S6.R15.Ledger` to the two remaining items (symmetric levels at steps m-1, m and the last space; hermitian level-prime data and remaining ties of L17).
- `P14_S2_c.tex`, `P14_S2_h.tex`, `P14_S2_i.tex`, `P14_S4_f.tex`: these cite `res:P7.S6.R15.Ledger`; the label is kept, but wording that describes the open sub-engines of L15/L17 as a whole should now point to the two remaining items only.

## EDITORS' ITEMS

- L17 Step 1 proves the residue-field isomorphism by counting (both fields have T elements); the formalization proves it by surjectivity (L31 writes that argument). Both are correct; the sentence was left unchanged.
- The new lemmas add 17 pages (54 against 37).
- Per project practice, any finished video built from Part VII should be checked against this revision; no statement used by a video changed.
