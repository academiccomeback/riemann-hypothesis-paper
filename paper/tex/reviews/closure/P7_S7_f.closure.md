# Closure report (Pass 4, 9 Dec 2026): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Evidence: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.evidence.md`, section "CLOSURE (fourth pass, 9 Dec 2026)".

Build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_close4`): OK, 98 pages (73 in the pass-3 referee build, +25), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt (max 6pt), 0 `Missing character` warnings, 0 non-ASCII bytes, LF line ends. 145 undefined references, all to labels of other files; every `\cref` target is in this file or in `label_index.tsv` (checked by script). Every name in a `\Lean` or `\LeanRef` of the file exists in the lookup database (554 names checked; the one exception is the pre-existing spelling `aux\textsubscript{3}`).

Summary. The Ledger had three items. (C) is discharged in `res:P7.S7.R33.L49`. (A) is reduced from five sub-engines (about 564 declarations) and nine clauses of `AdmB` to ONE statement, the bound (AT) `eq:P7.S7.R33.AT` for atypical paths (190 declarations behind it). (B) was not started. One Ledger remark before, one after.

Run 2 (follow-up run of this pass, same day; its own report is `P7_S7_f.closure.run2.md`). Item (A), reduced by run 1 to the bound (AT), is written in full: new lemmas `res:P7.S7.R33.L52` to `res:P7.S7.R33.L55`; `res:P7.S7.R33.L51` (b) is now unconditional. Item (A) is removed from the Ledger. Item (B) is not written. Build after run 2: 105 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt. One Ledger remark at the end of the pass, naming only (B).

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| rem:P7.S7.R33.ledger | (A) `G.Joints.valuation_transport_of_lemma` (`admB2`) and `G.Joints.transport_statement_holds` (`TypeDecompositionsCommute`) | (4) real argument, (3) for parts (b), (d), (e) | written: `res:P7.S7.R33.L42` (valuation calculus over a DVR; renaming and base change; bounds for standard path polynomials). Needs (Adm4)(i), and (Adm6) for part (f) |
| rem:P7.S7.R33.ledger | (A) `G.Joints.space_statement_of_lemmas` (`NestedTypeBound`, 58) | (4) real argument | written: `res:P7.S7.R33.L43`, six clauses, incl. the saturation used in `res:P7.S7.R33.L34` (c). Needs (Adm6), (Adm7), (Adm9), (Adm15) |
| rem:P7.S7.R33.ledger | (A) `SelectionLemmas.Pf.restMem_of` (46) | (4) real argument | written: `res:P7.S7.R33.L45` (property (2) of `L34` (d)), with the numerical facts `res:P7.S7.R33.L44` |
| rem:P7.S7.R33.ledger | (A) `SelectionLemmas.Pf.restSum` (52) | (4) real argument | written: `res:P7.S7.R33.L46` (property (5)) |
| rem:P7.S7.R33.ledger | (A) `SelectionLemmas.Pf.restInd` (69) | (4) real argument | written: `res:P7.S7.R33.L47` (property (3)) |
| rem:P7.S7.R33.ledger | (A) `SelectionLemmas.Pf.generator_modulo_uniformiser_of_adm` (103) | (4) real argument | written: `res:P7.S7.R33.L48` (property (1)) |
| rem:P7.S7.R33.ledger | (A) `SelectionLemmas.Pf.good_path_weight` (294) | (4) real argument for all but one statement; that statement (5) still open | written: `res:P7.S7.R33.L50` (path data; total count; number of paths; typical implies good; count of good paths GIVEN the bound (AT)) and `res:P7.S7.R33.L51` (dictionary for a segment, final numerics, property (4) given (AT)). Open: the bound (AT), `SelectionLemmas.Pf.T.atypical_path_small_weight` (190) |
| rem:P7.S7.R33.ledger | (A) `G.TopChoiceBounds.symbol_space_orbit_holds` (`PathPairCorrespondence`) | (1) written elsewhere | it is the frame system built in the proof of `res:P7.S7.R33.L13`; the statement is spelled out in the proof of `res:P7.S7.R33.L23` (i) |
| rem:P7.S7.R33.ledger | (A) five clauses of `AdmB` that are tool conclusions (`TensorColumnFamily`, `BranchingColumnFamily`, `GlobalSectionsSchur`, `BracketPolynomialSpan`, `GradedLatticeStable`) | (3) routine for the translation (identities); (6) inherited for the content | one sentence in the proof of `L23` (i): they are (Adm15), (Adm4), (Adm6), (Adm7), (Adm9), supplied by `res:P7.S7.R13.L30` |
| rem:P7.S7.R33.ledger | (C) `G.second_theorem_closed_everywhere` (177): the 37 clauses of the admissibility package | (1), (3), (4), (6), by source | written: `res:P7.S7.R33.L49`, which lists the five sources (P1) to (P5) of the 37 clauses |
| rem:P7.S7.R33.ledger | (C) `G.tool_statements_hold` (630) | (6) inherited | one sentence citing `res:P7.S7.R13.L30`; open parts are in `res:P7.S7.R13.Ledger` |
| rem:P7.S7.R33.ledger | (C) translations in `G.Joints` (18 used in the package, 5 in `AdmB`) | (3) routine | all 23 are identities (each proof is `:= h`, read); pointers in `L49` and in the proof of `L23` (i) |
| rem:P7.S7.R33.ledger | (C) `G.TopChoiceBounds` (`orbit_positions_admitted_holds`, `orbit_counts_admitted_holds`, via `master_orbit_lemma_holds`, 19) | (1)/(3) | described in `L49` (P3): consequences of the definition of good patterns; not used in this form by the proofs on the page |
| rem:P7.S7.R33.ledger | (C) `G.derived_statements_with_constants` (55), `G.split_theorem_with_constants` (3) | (3) pointer only | they discharge two hypotheses that the first Lean root discards (`rem:P7.S7.R33.formal` (1)); nothing is needed on the page. See EDITORS' ITEMS 3 |
| rem:P7.S7.R33.ledger | (B) `PlaneGram.stmt` (544), `PairMembershipBlocks.restMEM_of_last` (386), `Proposition5Numerics.proposition5_holds` (431) | (5) still open | not started; Ledger text kept |
| rem:P7.S7.R33.ledger | run 2: (A) the bound (AT), `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight` (190) | (4); routine steps (3) | written: `res:P7.S7.R33.L55` with `res:P7.S7.R33.L52`, `res:P7.S7.R33.L53`, `res:P7.S7.R33.L54`; item (A) removed from the Ledger |
| rem:P7.S7.R33.ledger | run 2: (A) `Formalism.InvariantFactorPaths.BranchingDimensions.Top.lemma_t_one` (138) = `pathWeightBound_of` + seven components | (4) | written: Steps 2 to 5 of `res:P7.S7.R33.L55` |
| rem:P7.S7.R33.ledger | run 2: (A) `logBinomialProperties` (5), `logBinomialDeficit` (4), `TTyp.bracket` | (4) deficit inequality; (3) elementary properties | written: `res:P7.S7.R33.L52` |
| rem:P7.S7.R33.ledger | run 2: (A) `logWeylDimensionEstimate` (26) | (4) | written: `res:P7.S7.R33.L53` |
| rem:P7.S7.R33.ledger | run 2: (A) `pathTailBounds` (29), with `pathEntryBounds` (2), `pathInterlacingCriterion` (5) | (4) | written: `res:P7.S7.R33.L54` |
| rem:P7.S7.R33.ledger | run 2: (A) `logRankEstimate` (2), first half | (3) | one line in `res:P7.S7.R33.L55`, Step 3, with `res:P7.S7.R33.L52` (a) |
| rem:P7.S7.R33.ledger | run 2: (A) translation `toL`, `toL_Hyp`, `toL_TData`, `typ_of_Typical`, `toL_wt` | (3); `toL_wt` (1) via `res:P7.S7.R40.L15` (a) | one sentence and pointers in `res:P7.S7.R33.L55` |
| rem:P7.S7.R33.ledger | run 2: (B) `restMEM_of_last` (386), `proposition5_holds` (431), `PlaneGram.stmt` (544) | (5) still open | `restMEM_of_last` scoped at statement level (see STILL OPEN); nothing written |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R33.L42` - added: valuation calculus over a DVR, invariance under renaming and base change, bounds for standard path polynomials.
- `res:P7.S7.R33.L43` - added: structure of the segment spaces (span, independence, saturation, joint types, criterion, lifting from the residue field).
- `res:P7.S7.R33.L44` - added: numerical facts (N1) to (N6) for the coarse objects.
- `res:P7.S7.R33.L45` - added: the path family lies in the coarse segment module (property (2) of `L34` (d)).
- `res:P7.S7.R33.L46` - added: the summation over labels and frame degrees (property (5)).
- `res:P7.S7.R33.L47` - added: linear independence of the path family (property (3)).
- `res:P7.S7.R33.L48` - added: coarse generators lift to generators modulo the uniformiser (property (1)).
- `res:P7.S7.R33.L49` - added: discharge of the admissibility package (sources of its 37 clauses).
- `res:P7.S7.R33.L50` - added: counting good Pieri paths for a path datum; part (d) is conditional on the bound (AT).
- `res:P7.S7.R33.L51` - added: the count of good paths in a segment (property (4)), conditional on the bound (AT).
- `res:P7.S7.R33.L23` - changed: statement unchanged; status paragraph and proof rewritten (complete given the inherited tool conditions and the bound (AT)).
- `res:P7.S7.R33.L30` - changed: statement unchanged; status paragraph and one sentence of the proof now cite `res:P7.S7.R13.L30` instead of the former Ledger item (C).
- `res:P7.S7.R33.L25` - changed: one sentence of the proof (source of the five tool clauses).
- `res:P7.S7.R33.L7` - changed: one sentence of the proof (what the proof depends on).
- `rem:P7.S7.R33.formal` - changed: two sentences of (1) now point to `res:P7.S7.R33.L49`.
- `rem:P7.S7.R33.ledger` - changed: two open items (A), (B) and one inherited sentence; former item (C) removed.
- `res:P7.S7.R33.L52` - added (run 2): the log-binomial function, its elementary properties, the Abel-summation deficit inequality, and the majorization inequality for positive parts against a 4-lacunary sequence.
- `res:P7.S7.R33.L53` - added (run 2): two-sided estimate of the logarithm of Weyl's product by the log-binomial sums of the positive and negative parts.
- `res:P7.S7.R33.L54` - added (run 2): tail bounds along a path of a path datum and propagation of a tail deficit.
- `res:P7.S7.R33.L55` - added (run 2): the bound (AT) for every path datum and every atypical path.
- `res:P7.S7.R33.L51` - changed (run 2): part (b) no longer assumes (AT) (unconditional, the form of `good_path_weight`); proof cites `res:P7.S7.R33.L55`.
- `res:P7.S7.R33.L23` - changed again (run 2): statement unchanged; status paragraph (one upstream input), proof header and two sentences.
- `res:P7.S7.R33.L7` - changed again (run 2): statement unchanged; one sentence of the proof (dependencies of `L14`, `L21`).
- `rem:P7.S7.R33.formal` - changed again (run 2): one sentence of (1).
- `rem:P7.S7.R33.ledger` - changed again (run 2): item (A) removed; only (B) remains.

## STILL OPEN

- `rem:P7.S7.R33.ledger` (A): closed in run 2 (`res:P7.S7.R33.L52` to `res:P7.S7.R33.L55`); no longer open.
- `rem:P7.S7.R33.ledger` (B). What: signed-chain Gram clause of `res:P7.S7.R33.L30` (i). Lean entry point: `Formalism.MainNotions.TestSideCounting.plane_gram_of_admitted` via `Formalism.MainNotions.PlaneGram.stmt`. Size: 544 declarations. Not started.
- `rem:P7.S7.R33.ledger` (B). What: dual-side membership of `res:P7.S7.R33.L30` (ii). Lean entry point: `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (with `Formalism.MainNotions.LetterSubstitution.noOpStep`, 33, `Formalism.MainNotions.TraceSpectra.restChain`, 59, `Formalism.MainNotions.PairMembershipBlocks.restLink`, 54). Size: 386 declarations. Not started.
- `rem:P7.S7.R33.ledger` (B). What: signed-chain diagonal estimate of `res:P7.S7.R33.L30` (ii). Lean entry point: `Formalism.MainNotions.Proposition5Numerics.proposition5_holds`. Size: 431 declarations. Not started.
- Run 2 scoping of (B) for the next editor: `restMEM_of_last` is `memCondition_of_theoremII` applied to `lemma5a_of_monomial` (through `rest5aMono_of_cut`, with `restT` 47, `restN` 45, `restTh` 7, `restSP` 4) and to `restWord_of_steps` (83) with `opSteps_of` (114), under the hypotheses `NoOpStep`, `RestPl`, `RestArithStep`; `memAt_of_wordConditionAt` reduces membership, by linearity, to the generators (Lemma 5a, window `(0,1/8)`) and to the effect of an operator word (window `(1/8,3/8)`).

## INHERITED

- `rem:P7.S7.R33.ledger`; upstream `res:P7.S7.R13.Ledger` (through `res:P7.S7.R13.L30`): the admission conditions used here are (Adm4)(i), (Adm6), (Adm7), (Adm9), (Adm15) in `L42`, `L43`, `L45`, `L47`, `L48`, `L23`; (Adm6) to (Adm9), (Adm11) and the field multidegree divisibility property in `L25`, `L30`, `L38`, `L41`; all seventeen tool conclusions in `L49` (P2). Upstream currently lists (Adm5), (Adm6), (Adm8), (Adm9), (Adm11)/(Adm20) and (Adm15) as open.
- Run 2: unchanged. The new lemmas `res:P7.S7.R33.L52` to `res:P7.S7.R33.L55` use, of the admission package, only Weyl's formula in count form, `res:P7.S7.R40.L15` (a) of `P7_S7_e` (the clause `admB3`, as in the formalization).

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add the ten new labels `res:P7.S7.R33.L42` to `res:P7.S7.R33.L51` (all lemmas; `L42` to `L48`, `L50`, `L51` stand between `L34` and `L23`; `L49` stands before the theorem `res:P7.S7.R33`).
- `P7_S7_g.tex` (`res:P7.S7.R13.L30`, `res:P7.S7.R13.Ledger`): this file now depends on that lemma by name for (Adm4), (Adm6), (Adm7), (Adm9), (Adm15) and for the field multidegree divisibility property; if the label or the lettering (a), (b) of `res:P7.S7.R13.L30` changes, the citations here must follow.
- Run 2, `label_index.tsv`: add also `res:P7.S7.R33.L52`, `res:P7.S7.R33.L53`, `res:P7.S7.R33.L54`, `res:P7.S7.R33.L55` (lemmas between `res:P7.S7.R33.L50` and `res:P7.S7.R33.L51`) and `eq:P7.S7.R33.wyk`.

## EDITORS' ITEMS

1. Setting of the new lemmas. `res:P7.S7.R33.L34` assumes only "a discrete valuation ring with uniformiser dividing p"; `L43`, `L45`, `L47`, `L48` assume a uniformised datum (complete DVR), as the Lean statements do (`UniformizedDVR`), because (Adm6) is stated for uniformised data. In `L23` (ii) the ring of an unramified quadratic setting is such a datum (said in the proof). The printed statement of `L34` (c) still carries the parenthesis "(as supplied by the nested-type saturation property of the admission package)"; it is now `L43` (iii). Statement left unchanged, by rule.
2. `res:P7.S7.R33.L49` (P1): the list of results of `res:P7.S7.R40` proving the thirteen package fields is carried over from the pass-3 Ledger (C), source (1); the correspondence field by field was not re-verified in this pass.
3. `rem:P7.S7.R33.formal` (1) says the first Lean root discards its two further hypotheses. That sentence predates this pass and was not re-verified. It is the reason nothing is written for `derived_statements_with_constants` (55) and `split_theorem_with_constants` (3). If it is wrong, those two become open entry points (the second feeds `PlaneGram.stmtE`, part of (B)).
4. `res:P7.S7.R33.L44` proves `B^w >= m_0` and the other numerical facts from `C_k >= 32`; the formalization assumes `1088 <= C_k` there. The page statement is the stronger one, with its proof on the page.
5. In `L49` (P3), the package clauses `adm1` (positions in good patterns) and `adm2` (size bounds for good orbits) are described and pointed to the formalization (`master_orbit_lemma_holds`, 19 declarations); the page does not use them in that form. If the editors want them on the page, they are elementary and short.
6. The upstream file `P7_S7_g.tex` changed while this pass ran (line numbers moved); the two labels cited from it are in `label_index.tsv`.
7. Inline pointers `\LeanRef` in the new text allow line breaks after dots and after underscores (as in `P7_S7_g.tex`), to avoid overfull lines.
8. Run 2: `res:P7.S7.R33.L52` (a), (b) print only the clauses of `LogBinomialProperties` used on the page; `res:P7.S7.R33.L54` is printed for paths of a path datum, while `PathTailBounds` is stated for every well-formed letter structure. Recorded in the evidence.
9. Run 2: two routine steps follow a route different from, and equivalent to, the Lean: the bound `max(lambda_0,0)+max(-lambda_{K-1},0) <= 2aN` (Step 2 of `res:P7.S7.R33.L55`) comes from the tail bound `res:P7.S7.R33.L54` (i); the frame-step interlacing in `res:P7.S7.R33.L54` is read off the strip inequalities.
10. Run 2: `res:P7.S7.R33.L50` (d) is left conditional (its hypothesis is now `res:P7.S7.R33.L55`); `res:P7.S7.R33.L51` (b) is unconditional.
11. Run 2: the kept copy `P7_S7_f.closure.run1.md` named in the run-2 assignment was not present in `reviews/closure/`; this file served as the run-1 report.
