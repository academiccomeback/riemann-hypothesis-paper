# Closure report (fourth pass, 9 Dec 2026, run 2): P7_S6_c (unit P7.S6.R15)

File: `paper/tex/sections/P7_S6_c.tex` (backup before this run: `paper/tex/build/scratch_close4_P7_S6_c/P7_S6_c.before_run2.tex`). Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex" --name P7_S6_c_close4`: OK, 68 pages (54 after run 1, 37 before the fourth pass; +14 pages in this run, +31 in the pass), 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (pre-existing, 14pt); all 49 distinct undefined references are labels of other files listed in `reviews/label_index.tsv`. ASCII only, LF line endings. All Lean names in the new `\Lean`/`\LeanRef` entries exist in the declaration index. Open entry points: 4 at the start of the run, 0 at the end. Remarks listing open items: 1 before, 0 after (the label `res:P7.S6.R15.Ledger` is kept on a pointer remark because other files cite it). Evidence appended to `sections/P7_S6_c.evidence.md` under "CLOSURE (fourth pass, 9 Dec 2026), run 2".

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P7.S6.R15.Ledger | (1) `OneLevel.stepBefore_oneLevel` (open part `OneLevel.exists_gLevH`, dom 27) | (4) real argument | written: notation paragraph (J^{S,zeta}_n, lambda^S_b), `res:P7.S6.R15.L32`, `res:P7.S6.R15.L34` (a) |
| res:P7.S6.R15.Ledger | (1) `TC.levels_top_row_sym` (dom 36) | (4) real argument | written: `res:P7.S6.R15.L33`, `res:P7.S6.R15.L34` (b)-(d) |
| res:P7.S6.R15.Ledger | (2) `TC.herm_rest_tied` (dom 63) | (4) real argument | written: `res:P7.S6.R15.L35` |
| res:P7.S6.R15.Ledger | (2) `TC.hermitian_data_at_level_prime` (dom 136) | (4) real argument | written: `res:P7.S6.R15.L36`, `res:P7.S6.R15.L37` |

## CHANGED OR ADDED RESULTS

- Added before `res:P7.S6.R15.L15`: a notation paragraph "Symmetric pattern groups and symmetric block characters"; `res:P7.S6.R15.L32` (the column level group at step m-1), `res:P7.S6.R15.L33` (the level families at step m and on the last space), `res:P7.S6.R15.L34` (symmetric level structures at steps m-1, m and on the last space).
- Added before `res:P7.S6.R15.L17`: a Setting paragraph; `res:P7.S6.R15.L35` (level-zero splitting data on the hermitian side), `res:P7.S6.R15.L36` (local consequences of adelic relations at T), `res:P7.S6.R15.L37` (hermitian data at T, adelic compatibility and stabiliser maps).
- Changed proof of `res:P7.S6.R15.L15`: first sentence and Step 4 (items 3 and 4) cite L32-L34 in place of the "open" clauses.
- Changed proof of `res:P7.S6.R15.L17`: Step 2 is L37 (with L36); the step-0 part of Step 3 is L35; the sentence "not proved on the page" is removed.
- Rewrote `res:P7.S6.R15.Ledger` (label kept, retitled "Where the sub-engines of L15 and L17 are proved"): no open item remains; it records where each former item is proved.
- Header comment updated. No statement of Part 0, Part I, `res:P7.S6.R15`, or L1-L31 changed.

## STILL OPEN

None. All entry points of `res:P7.S6.R15.Ledger` are written on the page.

## INHERITED

None. The new lemmas use `res:P13.S2.R10.D1` (J_sym, (A1)-(A8)), `res:P14.S2.R30ba.D4` (column level families), `res:P14.S2.R31b.L1` (column inputs and validity), `res:P14.S4.O12.D1` ((TF2) local level groups at T) and the definition of data at T in `P14_S2_i.tex` (`res:P14.S2.R30ba.D6`, (c)-(e)), only through their statements.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv`: add `res:P7.S6.R15.L32` to `res:P7.S6.R15.L37` (titles: "The column level group at step m-1"; "The level families at step m and on the last space"; "Symmetric level structures at steps m-1, m and on the last space"; "Level-zero splitting data on the hermitian side"; "Local consequences of adelic relations at T"; "Hermitian data at T, adelic compatibility and stabiliser maps"). Also: `res:P14.S2.R30ba.D6` (defined in `P14_S2_i.tex`) is missing from the index; this run does not cite it by `\cref`, so the build is unaffected. Please add it.
- `P16_S15` (Appendix D ledger table): the row of `res:P7.S6.R15.Ledger` should now say that it has no open item (all sub-engines of L15/L17 are proved in L16, L13, L14, L18-L37).
- `P14_S2_c.tex`, `P14_S2_h.tex`, `P14_S2_i.tex`, `P14_S4_f.tex`: these cite `res:P7.S6.R15.Ledger`. The label is kept, but any wording that calls the sub-engines of L15/L17 open should cite L32-L37 instead (or drop the Ledger citation).
- `P14_S2_j.tex`, `res:P14.S2.R31b.L5`: its description of the step-m level family does not match the top family used in the formalization (`levGTop`, the meet of the parahoric group of the row type and the column-fixing group). `res:P7.S6.R15.L33` states it in the form the Lean uses. Please align the description (INFERRED from comparing the two statements).
- Run-1 request about `res:P14.S2.R26.L14` (the i <= m case at the reference label) still stands.

## EDITORS' ITEMS

- In the notation paragraph and in L32, the residue field is now written F' (it was kappa') and the residue order q_w (it was q). This avoids a clash with the kappa of the adelic factorisations and the q of the step-m frames.
- In L37 (T5), the two conditions on U_pt are argued from L29 and the frames 1. The Lean proof `HAt.tie_of_forms` was read only as far as its hypotheses, and the evidence marks this step INFERRED. The seen-prime clause (T1) is argued from the statement of `HAt.pos_iff_mem_Pv`.
- The Lean line of an older lemma (not touched in this run) spells a name `card\_stabilizer\_dvd$_2$`, and the name checker flags it. Please check whether the Lean name has a subscript.
- This run added 14 pages (68 against 54); the whole fourth pass added 31 (against 37).
- Per project practice, any finished video built from Part VII should be checked against this revision. No statement used by a video changed: only proofs changed, and new lemmas were added.
