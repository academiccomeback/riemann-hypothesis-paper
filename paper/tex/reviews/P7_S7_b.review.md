# Review: P7_S7_b (Part VII, section 7, "Local lattice theory at an inert prime", chunk 2 of 11)

**Files reviewed:** the writer's draft `tex/sections/P7_S7_b.tex` (71 KB, 18 pp.) and its evidence file `P7_S7_b.evidence.md`. A copy of the draft is kept at `tex/build/scratch_P7_S7_b_referee/P7_S7_b.draft.tex`.

**Unit:** one, `P7.S7.R38`, the mean-value theorem MV7. Blueprint tag: [Origin F | Mode prove | Evidence SR | Ready D | Split REQUIRED]. The writer did the statement pass and delivered a split into 18 items: D1, D2, L1-L16, R1 and Ledger. The theorem is printed with the label `res:P7.S7.R38`, the mark `\Origin{F}` and a `\Lean` line whose first name is the first root.

## Overall verdict: major

- **Main statement.** The statement of MV7 is correct. It matches `Formalism.CountingSumsFrames.TheoremMV7` hypothesis by hypothesis.
- **Main proof.** The proof of the theorem from L16, L10, L1 and L2 is correct, and so are the printed proofs of L1-L8, L11 and L14-L16. I checked each against its Lean proof body and redid the computations.
- **Majors (two).**
  - Remark R1(2) draws its conclusion from the wrong inequality.
  - The four ledgered lemmas (L9, L10, L12, L13) carry most of the deep content and are unproved. The unit is therefore not finished in the sense of W5.
- **Minors (ten).** They concern notation, a forward reference, a misstated induction step, missing N >= 1, Lean names in the running text, outside citations, process and layout.
- **Repairs.** Every finding except the ledger (2) and the process item (11) is repaired in place.

## Unit P7.S7.R38: verdict major (draft)

### (1) Statement: correct

**Lean read.** I read all of the following, statement and body:
- the root `Formalism.InvariantFactorPaths.MC.Top.theoremMV7 : TheoremMV7`;
- `Formalism.CountingSumsFrames.TheoremMV7`, `ChainOrderLetters`, `ConditionShape`, `SizeHypothesis`, `degreeAtPosition`, `lgSeg`, `kapSeg`, `epsSeg`;
- `Formalism.GM.M.Letters`, `Letters.total`, `Letters.takeD`, `Letters.setTies`, `Letters.snoc`;
- `TieData`, `TieData.Admissible`, `.S`, `.phi`, `.phis`, `.thrUpTo`, `.Ffull`, `.YYsp`;
- `Pol`, `PolZ`, `IntPol`, `MultiDeg`, `glAct`, `wt`, `GlStable`, `YCond`, `Y`, `YZ`, `gSpan`;
- `Formalism.GM.tieE`, `tieF`, `tiePhi`, `M.tiePhiAt`, `fock`, `fockN`, `goodCount`, `bad`;
- `WtSpC`, `HWC`, `MMw`, `MMwZ`, `HasOrder`, `initPart`, `FilE`, `grLat`;
- `freezeSub`, `freeze`, `tieGam`, `GramDeterminantGradedHypothesis`, `TM.AdaptedBasisExists`, `TM.smith_qp`.

**Clause by clause.**
- **(a)-(c).** These are `T.Admissible LL`, `ChainOrderLetters` (vec x iff x even) and `ConditionShape`.
- **(d).** This is `T.S (setTies top) i <= n0 i`.
- **(e).** This is `SizeHypothesis`. Its term `degreeAtPosition LLt (pos i + 1)` equals n^T_lambda, because `setTies` puts `n (choose ...)` at pos_i + 1 and pos is injective under (a). The printed fusion is therefore exact given (a).
- **Grid and average.** The grid is `piFinset (image (range Yl i) (j |-> n0 i + dd i * j))`. The average is a sum divided by the card of this finset, as printed.
- **Constants.**
  - kappa = 3(s+2) r^2 lg, with lg = log_p(8a+r) + 1.
  - D = floor(t(E+kappa) + kappa), an integer floor.
  - theta_lambda = 2S/Y + (2 kappa + 2 S lg/Y)/E, which is `epsSeg`.
- **Hypotheses p != 2, r >= 2, 1 <= Y_lambda, d_lambda >= 1, p not dividing d_lambda.** These are `IsCoprime (dd i : Z) p`.
- **Dropped binder.** The binder rho with rho = r - 1 does not occur in the conclusion. Dropping it is correct.
- **Totality conventions.**
  - Natural subtraction appears in Yl i - 1 (Yl >= 1) and in r + z - 1 (r >= 1), so it is honest.
  - Nat.log p 0 = 0 is stated in the conventions.
  - The sSup in `goodCount` is a maximum, because the family is bounded by rk L (D1(g), proved).
  - The truncated subtraction in `bad` is honest.
- No Lean identifier remains in the printed statement.
- **Definitions D1 and D2.** Each clause matches the Lean definitions above. In particular:
  - the action e^J_{cc'} (`glAct`);
  - the condition wt_0 <= M (`YCond`);
  - the tie projector, with sum over l <= deg(i) and binomial (deg i + deg i' + r + z - 1 choose l);
  - the freezing map (`freezeSub`) and fr_y = X^{y - |L|} sigma(F);
  - Gamma_z(y) (`tieGam`, with fock and not fockN, and the product over the letters of L);
  - H_w (`MMw`: Y meet HWC(univ minus rho) meet WtSpC(univ));
  - Y^sp (`YYsp`, built from `Ffull` with the freeze taken for the prefix of L[n]).

### (2) Proof

#### L16 and the theorem: correct

`theoremMV7` and `theoremMV7Of` (PROOF-READ) apply `theoremMXB` with:
- X = floor(8a + r), kappa = kapSeg, kappa' = (s+4) r^2 lg, lgv = lg, e_1 = floor(r^2 lg);
- the hypotheses HypP and HypW discharged through kapC <= e_1 (`dischargeP`, `dischargeW`);
- the Gram hypothesis supplied by `gram_hypothesis_of_log_bound`.

I redid (i)-(vi) of L16:
- (3/2)(2s+3) = 3s + 9/2 <= 3(s+2);
- e_1(2s+3) <= 3(s+2) r^2 lg;
- 3 lg <= 8 lg <= (2s+2) r^2 lg, so 3 lg + kappa' <= kappa;
- |L[n]| + r - 1 <= 2(8a+r) <= p(8a+r);
- 4|P| + r - 1 <= 3(8a+r) <= p(8a+r);
- K + 7 <= 2s + 6 <= 2(s+4).

All are correct.

L16 follows `theoremMXB_of_point` (PROOF-READ, 224 lines) step by step:
- adapted bases are chosen per prefix, matching `choose ... hAd`;
- the pointwise step is `hPW`, which is L14;
- the monotonicity step is `hMono`, which is L12(a);
- the per-progression mean is `hMG`, which is L11, together with the bound ((pos+4) r + 6) lgv <= (3/2)(N+2) r^2 lgv; I checked this bound;
- the counting identity is `hCount`, which is L12(b);
- the last step is `grid_average`, which is L15.

#### L11: correct

L11 follows `meanGamX_of`, `lead_part`, `lead_bound` and `per_rowX` (PROOF-READ). I redid every step.
- **Step 1.** c_I <= kappa, because S + o + r <= 2X <= pX.
- **Step 3.** |det B| >= prod_b |beta(e_b)| p^{-kappa'}.
- **Step 4.** v_p(beta(e)) + (S+o-e)/(p-1) < kappa + 1 + L' + 2(L'+1).
- **Step 5.** The parameters satisfy h = L' + 1, X < p^h and delta_0 = 2S <= p^h.

#### L6, L7, L8 and L15: correct

- **L6(b), L7.** `ValuationWindowLowerBound` and `WindowFullAP` are as printed.
  - In the Gauss-norm argument, each row with |varsigma_a| <= rho contributes at most rho.
  - The window count uses v_h(y) = min(h, v') <= #{i <= h : |y| < p^{1-i}}.
  - At most Y_0/p^i + 1 indices l fall in one residue class mod p^i.
  - The disjoint-disc argument holds because Y_0 <= p^h.
- **L6(a).** The Vandermonde route is correct: for 1 <= i <= j <= p^h, p^h/i lies in Z_p.
- **L8** (`DetBlockLead`) is correct.
- **L15** (`grid_average`) is correct.

#### L4: correct (own route)

The Lean statement `BadCrit` carries an extra saturation hypothesis on L_1. The printed proof does not need it, and I verified it in full:
- the x_a are primitive, because a row of U^{-1} has a unit entry;
- delta_a is nonzero with v_p(delta_a) <= D + c;
- y''_a = p^{D+c} delta_a^{-1} y'_a lies in L.

The archive's route is different. It uses the Smith normal form of a submodule (`badCrit_core`, read).

#### L3 and L5: correct, with finding 3 in L5(b)

- **L3(d), (e)** use own filtration arguments. They are correct. Each H_{e+1} is saturated in H_e, and the in_e-images are independent.
- **L5(a)** follows `phi_keeps` (PROOF-READ). Disjointness holds because J_gamma <= pos_lambda + 1 <= pos_mu. The weights are preserved.
- **L5(b)** follows `peel`, except for finding 3.

#### L14: correct

L14 follows `partnerMX_of_parts` (PROOF-READ):
- L_1 = W meet R^Z, with W = Y meet the intersection of ker(Q_lambda - id);
- primitive in L_1 implies primitive in Y^Z;
- the codimension bound comes from `codim_inf_le`;
- the exponent satisfies sum(K_lambda + floor E) + e_1(N+1) <= t(E + kappa) + kappa.

#### Ledgered lemmas L9, L10, L12, L13: statements correct, proofs absent

The statements match the Lean predicates (STATEMENT-READ):
- L9: `GamDeg`, `GamLead`, `GamIntC`. The exponent is (N+4)(r log) + 6 log with N = K.
- L10: `gram_hypothesis_of_log_bound`. The reduction was read.
- L12: `WeightSpaceDimMonotone`, `MonoCount`.
- L13: `YPartnerC` and `TieOpsX`, composed with `DischargeP` and `DischargeW` (the condition kapC p r total <= e_1). They are restricted to the fixed Smith decompositions, which is a specialisation.

Their proofs are not in the paper; see finding 2.

### (3) Completeness

- The one unit is present, in file order, with its label, origin mark and Lean line.
- All 170 Lean names in the `\Lean` lines and the Ledger exist in the index; I checked them with a script against `decls`.
- **Could the ledger entries be reconstructed from the Lean?**
  - Yes in principle: every entry point is a proved declaration in the archive.
  - The sizes are dominated subtrees of 62/163/80 (+84), 187, 28/29 and 202.
  - L12's `highest_weight_dim_monotone` alone is a 250-line proof. It draws on Casimir and highest-weight machinery in a 2860-line file.
  - Each entry is a separate tracing task. I did not reconstruct them in this pass.
  - L12 is the smallest and the natural first candidate.

### (4) Rules W1-W12 and density

- None of the forbidden phrases occurs (W3).
- British spelling is used, apart from "formalization", which the blueprint also uses.
- There are no em dashes.
- The density is appropriate. The routine lemmas (L1, L3(a),(b), L8, L15) are a few lines each and are needed under W3, so I recommend no cuts.
- Findings 4-12 below list the rule violations.

### (5) Build

- **Draft.** `--name P7_S7_b_ref`: OK, 18 pp., 0 undefined control sequences, 2 undefined references (`res:A.3.4`, expected), 14 overfull boxes > 10pt (max 44pt).
- **After repair.** `--name P7_S7_b`: OK, 19 pp., 0 undefined control sequences, 3 undefined references (all `res:A.3.4`), 0 multiply defined labels, 6 overfull boxes > 10pt (max 32pt).

## Findings (as found in the draft)

1. **MAJOR. Remark R1(2) infers in the wrong direction.**
   - *Problem.* The remark shows good_D >= #{invariant factors of valuation <= D}, which gives bad_D <= #{invariant factors of valuation > D}. It then states that the theorem bounds "the number of invariant factors ... of valuation > D". That needs the reverse inequality, which the remark does not prove. The evidence file admits that only one inequality was proved.
   - *Evidence.* `goodCount` and `bad` are defined through exact p^D-dual families, not through elementary divisors.
   - *Fix (done).* Prove equality. The ">=" direction uses the Smith decomposition of the Gram matrix. For "<=": if I_mu = p^{-D} A_1 G A_2^T, the terms with sigma_a = 0 or v_p(sigma_a) > D are divisible by p, so the remaining sum has rank at most #{v_p(sigma_a) <= D} and is invertible mod p.

2. **MAJOR. Four lemmas carry most of the content and are ledgered (W3, W5).**
   - *Problem.* L9 (Gamma as a polynomial, its top coefficient and its integral Mahler expansion), L10 (graded Gram bound), L12 (branching identity and monotonicity) and L13 (partners, tie operators, discharges) are stated but not proved. The census puts 19.6 of the unit's 25 estimated pages in this tracing queue.
   - *Status.* The ledger entries are honest and give their entry points, and the statements match Lean. But by W5 the unit is not finished.
   - *Fix.* Tracing tasks on `Formalism.GM.gamma_degree_bound`, `gamma_leading_term`, `Formalism.InvariantFactorPaths.MC.gamma_integral_holds`, `Formalism.GM.extendWeightBounded`, `Formalism.InvariantFactorPaths.L4.restricted_saturation_holds` (with `graded_bound_saturation_holds`, `graded_bound_pos_of_proj`, `highest_vector_projection_holds`), `Formalism.GM.DimensionMonotonicity.highest_weight_dim_monotone`, `Formalism.CountingSumsFrames.monomial_count`, `Formalism.InvariantFactorPaths.MC.tieOpsX_main`, `partner_condition_holds`, `Formalism.InvariantFactorPaths.PW.Top.dischargeP` and `dischargeW`.
   - *Outcome.* **Not repaired in this pass.**

3. **minor. L5(b): the induction step names the wrong vectors.**
   - *Problem.* "The induction hypothesis applies to u_1, y_1." But u_1 = phi_{lambda_2}...phi_{lambda_l} u is in general neither in Y' nor fixed by the Q's.
   - *Evidence.* `peel` applies the recursion to u, y: B(lcomp phi l u, lcomp Ts l y) = (prod c) B(u, y).
   - *Fix (done).* B(u_1, y_1) = c_{lambda_2}...c_{lambda_l} B(u, y), by the induction hypothesis for the same u and y.

4. **minor. D2(g) uses a later result.** The definition "fixes one Smith decomposition of every square matrix (they exist by L3(c))" depends on L3(c), which comes later.
   - *Fix (done).* D2(g) now defines only Smith decompositions and the count. The choice is fixed in a sentence after the proof of L3.

5. **minor. W6/C.1: fixed letters are reused, and the conventions paragraph says otherwise.**
   - *Problem.* The fixed letters o, m, t and epsilon are reused as o_L, m := ceil(kappa) - c_I, t_0/t_l and epsilon' (the level index in L8 and L11). Bound indices and element names from the C.1 list (a, b, j, k, l, f, u, x) are also used. The conventions paragraph says that "the letters with a fixed meaning in the paper are not used".
   - *Fix (done).* Renamed to \mathsf o, \mathsf m, y_0/y_l and e'. The conventions sentence now declares the residual bound uses (a, b, j, k, l as indices or counts; f, u, x as element names).

6. **minor. Live notation clashes.**
   - *Problem.* s_0 was the start point in L11 and also the first progression set in L15/L16; both are used in the proof of L16, step (2). z was the polynomial in L13(a) and also the twist map z_lambda in L13(b), in the same lemma, and again in L14.
   - *Fix (done).* The start point is now y_0, the same letter as in L6/L7. The polynomial is now F, F''.

7. **minor. C.1.9/W7: Lean identifiers in the running text.** About 25 `\texttt` Lean names stood in the body of the Ledger remark.
   - *Fix (done).* The remark now describes each entry in words, and a `\Lean` line after it carries the entry points.

8. **minor. The Ledger remark misstates the evidence.** It said "All other steps follow the Lean proofs listed", but L2, L3(a),(b),(d)-(f), L4, L6(a) and L8 are proved by the writer's own routes, as the evidence file says.
   - *Fix (done).* The remark now names these lemmas and states the archive's route for L4.

9. **minor. W3: justifications outside Appendix A.**
   - *Problem.* Gauss's lemma was cited to A. M. Robert's textbook. Legendre's formula and "Kummer's theorem" were quoted by name. The freeness of finitely generated torsion-free Z_p-modules was used without a reference.
   - *Fix (done).* Two-line computations were added: the Gauss norm via the least maximising indices, v_p(y!) = sum floor(y/p^i), and v_p binom(z+e, e) as a sum of 0/1 terms. The freeness now cites A.3.4.

10. **minor. Missing hypothesis N >= 1.** Lean has `[NeZero N]` in `YPartnerC`, `TieOpsX`, `PointMX` and `TheoremMXB`. L13(a), L13(b), L14 and L16 were stated for every N. They are harmless at N = 0, but they were not the formal statements.
    - *Fix (done).* "N >= 1" was added to L13(a), L13(b) and L16; L14 inherits it.

11. **minor. Process (W2/W9).**
    - *Problem.* The unit is Ready D and Split REQUIRED. The writer did the statement pass and the split and then wrote the text. The 18 split items carry ad hoc labels (`res:P7.S7.R38.D1`, `.D2`, `.L1`-`.L16`, `.R1`, `.Ledger`) that are not ids in `results_part7.jsonl`. The new statements of L9, L10, L12 and L13 are STATEMENT-READ only.
    - *Fix.* For the editors: number the split items, re-run the order check, and record the readiness of the new statements. **The referee cannot repair this.**

12. **minor. Layout.** There were 14 overfull boxes > 10pt (max 44pt), mostly long inline formulas in L5(b), L15 and L16.
    - *Fix (done).* Two inline formulas became displays and one display was split. 6 remain, the largest 32pt.

## Repair summary

- **Repaired:** findings 1, 3-10 and 12.
- **Not repaired:**
  - 2: the ledger needs tracing tasks.
  - 11: an editorial step.
- **Re-checks.** Every changed statement was re-checked against its Lean predicate. Finding 10 was checked against `[NeZero N]` in `YPartnerC`, `TieOpsX`, `PointMX` and `TheoremMXB`. The new proof text in R1(2) and the computations of finding 9 were verified by hand.
- **Evidence file.** A "REVIEW RESPONSES" section with one line per finding was appended to `P7_S7_b.evidence.md`.
- **Build.** The section builds under `--name P7_S7_b` with 0 undefined control sequences.
