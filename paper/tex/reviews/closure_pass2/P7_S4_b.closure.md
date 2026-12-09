# Closure report: P7_S4_b (units P7.S4.R09, P7.S4.R11)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S4_b.tex`. Ledger remarks before: 2; after: 0. Build
(`--name P7_S4_b_close`): OK, 34 pages (19 before), 0 undefined control sequences, 0 multiply defined labels, 29
undefined references (all to labels of other files that are in `label_index.tsv`), 2 overfull boxes > 10pt (in
untouched text). The blocker of the review (R09-1: proofs of the two Gaussian jet bounds) and the major finding
(R11-1: clause (h1)) are repaired: the arguments are on the page.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S4.R09.ledger | proof of `res:P7.S4.R09.L5` (Gaussian jet bound, several letters; `thmAGauss`) | (4) | proof written after the statement: Gauss-norm field, generic frame with Frobenius-twisted top rows, labels, unimodular label pairings, then `res:P7.S4.R09.L13` |
| res:P7.S4.R09.ledger | proof of `res:P7.S4.R09.L6` (one letter; `oneLetterGauss`) | (4) | proof written after the statement (uniform radii gamma_p) |
| res:P7.S4.R09.ledger | (i) weight lemma for a Gaussian (`LemmaS`) | (4) | new `res:P7.S4.R09.L9`, proof in five steps |
| res:P7.S4.R09.ledger | (i) weight of the inverse logarithm (`LemmaSt`, `logarithm_weight_comparison`) | (4) | new `res:P7.S4.R09.L8` |
| res:P7.S4.R09.ledger | (ii) factorial bound with radii (`LemmaR`) | (4) | new `res:P7.S4.R09.L7` (rules for weights, routine, with pointers), `res:P7.S4.R09.L10` (a), `res:P7.S4.R09.L11` (the form `LemmaRA` used by the chain) |
| res:P7.S4.R09.ledger | (iii) existence of a residually generic point (`GenericExists`) | (2) | cited in the proof of L5: Gauss norm on the polynomial ring is multiplicative (Bosch, Guntzer, Remmert, Non-Archimedean analysis, chap. 5, section 5.1); sentence that the formalization proves it directly, with pointer `residuallyGenericExists`; Appendix A request below |
| res:P7.S4.R09.ledger | (iii) `GaussPow`, `FrameJetEval`, `TransferB`, `LabelsExist` | (3) | one sentence and one pointer each (`gauss_sum_powers`, `frame_jet_evaluation`, `admissibleTransfer`, `oddExponentCount`); the jet evaluation identity is also derived from `res:P7.S3.R11` (b) |
| res:P7.S4.R09.ledger | (iii) chain `ThmAGeneric -> ThmAFrame -> ThmAGen -> ThmAOp -> ThmAJetA` | (4) | new `res:P7.S4.R09.L10` (b)-(d), `res:P7.S4.R09.L12`, `res:P7.S4.R09.L13` |
| res:P7.S4.R09.ledger | (iii) radii: `rowRadiusAssembly`, `ThmARadii` | (4) | written in the proof of `res:P7.S4.R09.L12` (Steps 0, 2, 3, 4) |
| res:P7.S4.R11.ledger | (i) radii at a prime of inert class (`UpperTheory.OrbitRadiiBounds.radii`) | (4) | new `res:P7.S4.R11.L7` (letter-degree programme with all odd distances, any n >= 2) and `res:P7.S4.R11.L8` |
| res:P7.S4.R11.ledger | (ii) factorial bound for theta product forms (`UpperTheory.norm_mfact_mul_coeff_le_of_B0S`) | (4) | new `res:P7.S4.R11.L9` |
| res:P7.S4.R11.ledger | the weight lemma `lemmaS` quoted as missing | (1) | now `res:P7.S4.R09.L9` (same file), cited in the proof of `res:P7.S4.R11.L9` |

Both Ledger remarks are deleted. The proof of clause (h1) of `res:P7.S4.R11` now cites `res:P7.S4.R11.L8` and
`res:P7.S4.R11.L9`. The status sentence of the last remark ("in the section on lift and column valuations later in
this Part") is replaced by `\cref{res:P7.S6.R02.L3}`.

## CHANGED OR ADDED RESULTS

- res:P7.S4.R09.L7 — added — rules for weighted valuations (sum, product, monotonicity, substitution, exponential, logarithm, factorials); roots `substitution_weight_bound` (`SubstWt`), `multiplicative_weight_le`, `radical_weight_monotone`, `exponential_weight_le`, `logarithm_weight_induction`, `factValA`.
- res:P7.S4.R09.L8 — added — inverse logarithms have weight rho_p at radii rho_p; existence and uniqueness of the inverse; roots `generalized_log_weight` (`GenLogWeight`), `generalized_log_inverse`.
- res:P7.S4.R09.L9 — added — weights of a Gaussian (`lemmaS` : `LemmaS`).
- res:P7.S4.R09.L10 — added — linear substitutions in a Gaussian: (a) `pure_cross_term_weight` (`PureCross`), (b) `jet_collapse`, (c) `frame_pure_formula`, (d) `frame_pure_weight` (`FramePure`).
- res:P7.S4.R09.L11 — added — factorial bound with radii (`lemma_R_log_loss` : `LemmaRA`).
- res:P7.S4.R09.L12 — added — one monomial at an adapted frame (`thmAJetA` : `ThmAJetA`).
- res:P7.S4.R09.L13 — added — frames with unimodular label pairings (`theorem_A_frame` : `ThmAFrame`).
- res:P7.S4.R11.L7 — added — the letter-degree programme with all odd distances (`UpperTheory.exists_nonneg_dual_fnum_sub_le_of_demand_near_mul`).
- res:P7.S4.R11.L8 — added — radii at a prime of inert class (`UpperTheory.OrbitRadiiBounds.radii`).
- res:P7.S4.R11.L9 — added — factorial bound for a theta product form (`UpperTheory.norm_mfact_mul_coeff_le_of_B0S`).

No printed statement of an existing numbered result was changed (`res:P7.S4.R09.L5`, `res:P7.S4.R09.L6` received
proofs; their statements and `\Lean` lines are verbatim). Unnumbered definitions added before the new lemmas (not
results): valued field and the valuation v; the classes W_rho(theta), W_rho(theta; mu_0); bi-power and pure exponents;
lin^M, B_M, frames, frame variables, top rows, Theta^x, Q_I, labels and admissible labels E(s); the identity
`eq:P7S4b-jeteval`.

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. **Gauss norm.** Statement in the form used: let k be a field with an ultrametric absolute value and
   k[X_1, ..., X_N] the polynomial ring; the Gauss norm |sum_n c_n X^n| = max_n |c_n| is multiplicative, |PQ| = |P||Q|.
   Hence it extends to an ultrametric absolute value on the field of fractions k(X_1, ..., X_N), which restricts to the
   given absolute value on k; and for k of characteristic 0 with |p| < 1, a polynomial with integer coefficients whose
   reduction modulo p is not zero has Gauss norm 1. Reference: S. Bosch, U. Guntzer, R. Remmert, *Non-Archimedean
   Analysis*, Grundlehren 261, Springer, chapter 5, section 5.1 (the Gauss norm on the Tate algebra is a valuation;
   the polynomial ring is a subring with the same norm). Used in: proofs of `res:P7.S4.R09.L5` and `res:P7.S4.R09.L6`
   (with k = C_p). The formalization proves it directly (`Formalism.DworkPowerSeriesWeights.residuallyGenericExists`).
2. **Duality theorem of linear programming.** Statement in the form used: let A be a real matrix and b, c real vectors
   such that the programmes max{c.x : x >= 0, Ax <= b} and min{y.b : y >= 0, yA >= c} are both feasible; then both optima
   are attained and they are equal. Reference: A. Schrijver, *Theory of Linear and Integer Programming*, Wiley, chapter 7
   (fundamental results on linear inequalities and linear programming; the duality theorem). Used in: proof of
   `res:P7.S4.R09.L1` (a) and, through it for every n >= 1, in `res:P7.S4.R11.L7`. The formalization proves the instance
   needed directly (`UpperTheory.exists_maxFlow_attained_and_isOptDual`, `Formalism.IncomingBounds.strongDuality`).

## REQUESTS TO OTHER FILES

- P16_S13_a (table of results and Lean roots): add rows for `res:P7.S4.R09.L7` to `res:P7.S4.R09.L13` and
  `res:P7.S4.R11.L7` to `res:P7.S4.R11.L9` (first roots as listed above); reason: new numbered lemmas.
- Appendix D (ledger list), wherever it enumerates the Ledger remarks: remove `res:P7.S4.R09.ledger` and
  `res:P7.S4.R11.ledger`; reason: both remarks are resolved and deleted (their labels no longer exist; no other file
  of `tex/sections` refers to them).
- `label_index.tsv`: regenerate (10 new lemma labels, 2 remark labels removed).
- P7_S4_b itself, not changed here: `res:P7.S4.R11.L1` uses the reserved letter q for the number of blocks (noted in
  `audit_P7_b.md`, style only); left as is because the instruction of this pass forbids changing statements without
  cause.

## EDITORS' ITEMS

- applied — "LP duality (Schrijver) reported to the editors for Appendix A": the citation in the proof of
  `res:P7.S4.R09.L1` (a) now gives author, title and chapter and says that the formalization proves the duality for
  this programme directly, with a pointer; Appendix A request 2 filed.
- dismissed — "R01 uses lambda for the diagrams, this file uses nu": the notation paragraph at the head of the file
  states the correspondence; P7.S5 and P7.S6 use nu; no change to the printed text is needed.
- dismissed (blueprint-only) — "the estimate of 12 pp. for R09 should be re-estimated"; "results used not in deps"
  (P7.S1.R01, P7.S1.R03, P7.S4.R01, P7.S4.R05, P3.S4.R02, P3.S4.R03, P2.S5.R05; this pass adds P7.S3.R01 (conventions),
  P7.S3.R02, P7.S3.R11 and P7.S6.R02.L3 as cross-references).
- length — the closure adds 15 pages (guide: about 10): the Lean development under the two Ledger remarks has about 290
  declarations and 4,000 lines; every lemma added carries a step of the argument.
