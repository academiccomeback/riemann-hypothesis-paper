# Closure report (Pass 4, run 2, 9 Dec 2026): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Evidence: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.evidence.md`, section "CLOSURE (fourth pass, 9 Dec 2026), run 2" and "DELEGATED TO THE FORMALIZATION (fourth pass, run 2)". This is the follow-up run of the fourth pass; the first run's report is `P7_S7_f.closure.md` (no file `P7_S7_f.closure.run1.md` was found in this folder; `P7_S7_f.closure.md` was taken as the run-1 report, and run 2's rows are appended to it).

Build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_close4`): OK, 105 pages (98 after run 1, +7), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt (max 9pt), 0 non-ASCII bytes, LF line ends. 147 undefined references, all to labels of other files; every `\cref` target is in this file or in `label_index.tsv` (checked by script). Every name in a `\Lean` or `\LeanRef` of the file exists in the lookup database (596 names; the one exception is the pre-existing spelling `aux\textsubscript{3}`).

Summary. The Ledger had two open items after run 1: (A) the bound (AT) for atypical paths (one entry point, 190 declarations) and (B) three sub-engines of `res:P7.S7.R33.L30` (about 1,361 declarations). Run 2 wrote (A) in full (four new lemmas `res:P7.S7.R33.L52` to `res:P7.S7.R33.L55`) and removed it from the Ledger. (B) was not written. One Ledger remark before, one after (now naming only (B)).

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| rem:P7.S7.R33.ledger | (A) `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight` (190): the bound (AT) `eq:P7.S7.R33.AT` | (4) real argument; routine steps (3) | written: `res:P7.S7.R33.L55` (the bound for every path datum; three cases (T1), (T2), (T3)), using `res:P7.S7.R33.L52`, `res:P7.S7.R33.L53`, `res:P7.S7.R33.L54`; item removed from the Ledger |
| rem:P7.S7.R33.ledger | (A) sub-engine `Formalism.InvariantFactorPaths.BranchingDimensions.Top.lemma_t_one` (138) = `pathWeightBound_of` (26) + seven components | (4) | written: `res:P7.S7.R33.L55`, Steps 2 to 5 |
| rem:P7.S7.R33.ledger | (A) component `logBinomialProperties` (5), `logBinomialDeficit` (4), `TTyp.bracket` | (4) for the deficit inequality, (3) for the elementary properties | written: `res:P7.S7.R33.L52` |
| rem:P7.S7.R33.ledger | (A) component `logWeylDimensionEstimate` (26) | (4) | written: `res:P7.S7.R33.L53` |
| rem:P7.S7.R33.ledger | (A) component `pathTailBounds` (29) (with `pathEntryBounds` 2, `pathInterlacingCriterion` 5 for the frame steps) | (4) | written: `res:P7.S7.R33.L54`; the frame-step interlacing and the entry bounds are derived directly on the page (see EDITORS' ITEMS 2) |
| rem:P7.S7.R33.ledger | (A) component `logRankEstimate` (2), first half | (3) | one line in Step 3 of `res:P7.S7.R33.L55` with `res:P7.S7.R33.L52` (a) |
| rem:P7.S7.R33.ledger | (A) translation `toL`, `toL_Hyp`, `toL_TData`, `typ_of_Typical`, `toL_wt` (rest of the 190) | (3) routine; `toL_wt` is (1) via `res:P7.S7.R40.L15` (a) | one sentence and pointers in `res:P7.S7.R33.L55` |
| rem:P7.S7.R33.ledger | (B) `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386) | (5) still open | scoped at statement level only (see STILL OPEN); nothing written |
| rem:P7.S7.R33.ledger | (B) `Formalism.MainNotions.Proposition5Numerics.proposition5_holds` (431) | (5) still open | not started |
| rem:P7.S7.R33.ledger | (B) `Formalism.MainNotions.TestSideCounting.plane_gram_of_admitted` via `Formalism.MainNotions.PlaneGram.stmt` (544) | (5) still open | not started |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R33.L52` - added: the log-binomial function `lb_t`, its elementary properties, the Abel-summation deficit inequality, and the majorization inequality for positive parts against a 4-lacunary sequence.
- `res:P7.S7.R33.L53` - added: two-sided estimate of the logarithm of Weyl's product by the log-binomial sums of the positive and negative parts.
- `res:P7.S7.R33.L54` - added: tail bounds along a path of a path datum and propagation of a tail deficit to the last stage.
- `res:P7.S7.R33.L55` - added: the bound (AT) `eq:P7.S7.R33.AT` for every path datum and every atypical path.
- `res:P7.S7.R33.L51` - changed: part (b) no longer assumes (AT) (now unconditional, the form of `good_path_weight`); its proof cites `res:P7.S7.R33.L55`.
- `res:P7.S7.R33.L23` - changed: statement unchanged; status paragraph (one upstream input left), proof header and two sentences of the proof.
- `res:P7.S7.R33.L7` - changed: statement unchanged; one sentence of the proof (dependencies of `L14` and `L21`).
- `rem:P7.S7.R33.formal` - changed: one sentence of (1).
- `rem:P7.S7.R33.ledger` - changed: item (A) removed, header rewritten; item (B) unchanged.

## STILL OPEN

- `rem:P7.S7.R33.ledger` (B). What: the signed-chain Gram clause of `res:P7.S7.R33.L30` (i) and clause (ii) (dual-side membership and signed-chain diagonal estimate). Lean entry points: `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386 declarations; with `Formalism.MainNotions.LetterSubstitution.noOpStep` 33, `Formalism.MainNotions.TraceSpectra.restChain` 59, `Formalism.MainNotions.PairMembershipBlocks.restLink` 54), `Formalism.MainNotions.Proposition5Numerics.proposition5_holds` (431), `Formalism.MainNotions.TestSideCounting.plane_gram_of_admitted` via `Formalism.MainNotions.PlaneGram.stmt` (544). Size: about 1,361 declarations. Scoping done in run 2 (for the next editor): `restMEM_of_last` is `memCondition_of_theoremII` applied to `lemma5a_of_monomial` (through `rest5aMono_of_cut`, with `restT` 47, `restN` 45, `restTh` 7, `restSP` 4) and to `restWord_of_steps` (83) with `opSteps_of` (114), under the hypotheses `NoOpStep`, `RestPl`, `RestArithStep`; `memAt_of_wordConditionAt` reduces membership to the generators (Lemma 5a, window `(0,1/8)`) and to the effect of an operator word (window `(1/8,3/8)`), by linearity of the membership condition.

## INHERITED

- `rem:P7.S7.R33.ledger`; upstream `res:P7.S7.R13.Ledger` (through `res:P7.S7.R13.L30`): unchanged from run 1 (the tool conclusions (Adm1)-(Adm20) and the field multidegree divisibility property). The new lemmas `res:P7.S7.R33.L52` to `res:P7.S7.R33.L55` use, of the admission package, only Weyl's formula in count form, `res:P7.S7.R40.L15` (a) of `P7_S7_e` (the clause `admB3`, as in the formalization), cited there and not re-examined in this run.

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add the four new labels `res:P7.S7.R33.L52`, `res:P7.S7.R33.L53`, `res:P7.S7.R33.L54`, `res:P7.S7.R33.L55` (all lemmas; they stand between `res:P7.S7.R33.L50` and `res:P7.S7.R33.L51`) and the equation label `eq:P7.S7.R33.wyk` (in the proof of `L55`), in addition to the ten labels requested by run 1.

## EDITORS' ITEMS

1. Statements printed with fewer clauses than the Lean declaration on their `\Lean` line: `res:P7.S7.R33.L52` (a), (b) print the clauses of `LogBinomialProperties` that the page uses and omit the derivative, strict positivity, antitonicity and the two-sided bound `k'/(y+k') <= fT' <= k'/(y+1)`; `res:P7.S7.R33.L54` is printed for the paths of a path datum, while `PathTailBounds` is stated for every well-formed letter structure and every path. Recorded in the evidence; nothing on the page uses the omitted clauses or the more general setting.
2. Two steps follow a different but equivalent route from the Lean: the bound `max(lambda_0,0)+max(-lambda_{K-1},0) <= 2aN` in Step 2 of `res:P7.S7.R33.L55` is taken from the tail bound `res:P7.S7.R33.L54` (i) (the formalization uses the entry bounds of `PathInterlacingCriterion` and `TTyp.be_le`); the interlacing of truncated stages at the frame steps in `res:P7.S7.R33.L54` is read off the strip inequalities (the formalization uses `interl_of_path`). Both are short and printed.
3. `res:P7.S7.R33.L50` (d) is left as a conditional statement (its hypothesis is now discharged by `res:P7.S7.R33.L55`); `res:P7.S7.R33.L51` (b) was made unconditional, which matches `good_path_weight`.
4. In the proof of `res:P7.S7.R33.L55` the letters are chosen to avoid clashes with the file's notation: `k'` of the formalization is `\mathsf k'=K-2N`, the end weight of `mu^tan` is called `lambda` (L50's proof uses `kappa` for the path `mu^tan` itself), the losses are `\mathsf L^{+}`, `\mathsf L^{-}`.
5. The kept copy `reviews/closure/P7_S7_f.closure.run1.md` named in the assignment does not exist; the run-1 report is `reviews/closure/P7_S7_f.closure.md`, to which run 2 appended its rows.
