# Closure report: P6_S5_b (third closing pass, 6 Dec 2026)

Units P6.S5.R08, P6.S5.R11 (lemmas L1 to L15), P6.S5.R12 (lemmas L1 to L3). Prior passes are archived in `reviews/closure_pass1/P6_S5_b.closure.md` and `reviews/closure_pass2/P6_S5_b.closure.md`.

Ledger remarks before this pass: 2 (`rem:P6.S5.R11.ledger`, `rem:P6.S5.R12.ledger`). After: 0 (both converted to 1-sentence non-Ledger `[Note]` remarks retaining their labels because `P14_S2_k.tex` cites them). Per the special rule for `P6_S5_b`, `res:P6.S5.R08` ("Per-lift ledger") is a numbered mathematical result, not a gap Ledger remark, and is untouched. Build: OK, 33 pages (35 before Pass 3; `pages_added = -2`), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` matches in `main.log`; all 58 distinct `\cref`/`\Cref`/`\eqref` targets exist in `P6_S5_b.tex` or `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S5.R11.ledger | (Core) core conditions `(D1)` of the realisation datum (`GlobalTheory.Hk3.Core`) | (1) | WRITTEN ELSEWHERE NOW: verified `res:P6.S4.R05.D1` (real datum and face) and `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e) (all six law groups of `GlobalTheory.Hk3.Core` unfolded to primitive notions in `P6_S4_b.tex`). Updated the setting paragraph and `(D1)` in `P6_S5_b.tex` to cite them; replaced `rem:P6.S5.R11.ledger` `[Ledger]` with a 1-sentence `[Note]` remark (retaining the label for `P14_S2_k.tex`). |
| rem:P6.S5.R12.ledger | (R12b) Galois output `(G1)`--(G3) of Step `(O2)` of `res:P6.S5.R12` (`GlobalTheory.ConjRatLiftFive.conjRatLift5`) | (1) | WRITTEN ELSEWHERE NOW: verified `res:P14.S4.D06.L3` and `res:P14.S4.D06.L7` in `P14_S4_a.tex` (proving `GalOut` from the five core clauses, reducing on the page to `L4`--`L6`, with non-base sub-engines tracked in `rem:P14.S4.D06.L6.ledger`; no circularity with `res:P6.S5.R12`). Updated line 501 and Step `(O2)` of the proof of `res:P6.S5.R12` to verify all hypotheses of `res:P14.S4.D06.L7` at unit phase, instantiate `(G2)` at a bridge family tie from `res:P6.S4.R05.D2`~(G2b)(1), extend $\sigma\circ\sigma_0^{-1}$ to $\alpha\in\operatorname{Aut}(\C)$, and deduce `(G1)`--(G3); replaced `rem:P6.S5.R12.ledger` `[Ledger]` with a 1-sentence `[Note]` remark (retaining the label for `P14_S2_k.tex`). |

## CHANGED OR ADDED RESULTS

- res:P6.S5.R11 — changed (setting wording and `(D1)` only: now cites `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e) for the realisation datum, face and six core law groups; no mathematical change to the statement of `res:P6.S5.R11` or `L1`--`L15`).
- rem:P6.S5.R11.ledger — changed (converted from `[Ledger]` to 1-sentence non-Ledger `[Note]` remark pointing to `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2`; label retained for `P14_S2_k.tex`).
- res:P6.S5.R12 — changed (proof only: line 501 and Step `(O2)` now deduce `(G1)`--(G3) from `res:P14.S4.D06.L7` at unit phase with full hypothesis verification; statement unchanged).
- rem:P6.S5.R12.ledger — changed (converted from `[Ledger]` to 1-sentence non-Ledger `[Note]` remark pointing to `res:P14.S4.D06.L7` and `rem:P14.S4.D06.L6.ledger`; label retained for `P14_S2_k.tex`).

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P14_S2_k.tex`, `res:P14.S2.R31e.L6` (line 354), `res:P14.S2.R31e.L16` (line 389), `rem:P14.S2.R31e.L16.ledger` (line 399), `rem:P14.S2.R31e.L1.ledger` (line 443), `rem:P14.S2.R31e.L3.ledger` (line 467): update citations of `rem:P6.S5.R11.ledger` to `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2` (core conditions now defined to primitive notions in `P6_S4_b.tex`), and update citations of `rem:P6.S5.R12.ledger` to `res:P14.S4.D06.L7` and `rem:P14.S4.D06.L6.ledger` (Galois output now proved in `P14_S4_a.tex`, with remaining non-base sub-engines tracked in `rem:P14.S4.D06.L6.ledger`). Both labels remain defined on `[Note]` remarks in `P6_S5_b.tex`, so there are 0 dangling references.

## EDITORS' ITEMS

none
