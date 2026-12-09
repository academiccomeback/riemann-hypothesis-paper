# Referee report: P7_S7_g (unit P7.S7.R13, Local Theorem I, with lemmas L1-L24)

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_g.tex` (writer's draft, 560 lines, 27 pages).
Build of the draft (`--name P7_S7_g_ref`): OK, 27 pages, 0 undefined control sequences, 31 undefined references (other sections), 8 overfull boxes.

## Verdict for the unit

**P7.S7.R13: major** (two major findings, twelve minor; no blocker). All findings repaired in place (see the end).

The printed Theorem matches the Lean statement. Lean: `first_theorem_threshold_functions` (exists T0 > 0 and functions T2, C, for all C0 >= T0, for all CH >= T2(C0), for every D7, `Conclusion2 D C0 CH (C C0)`). `Conclusion2` unfolds through `HypI` (24 conjuncts), `meanKap`, `IaZ`, `IbZ`, `WeightI`, `IsBaseWeight`, `IsDominant`, `tI`, `LPprime`, `LPprimeAt`, `GoodRankK`, `Nsrc`, `Ntgt`, `Re`, `Re'`, `HLe`, `LeAt`, `be`, `Ar`, `lamAt`. I checked all of these against (I1)-(I8), t_I, the base weight, LP' and the conventions paragraph. They agree, including delta_I = `deI CH ...`, the c inside t_I, the odd-letter sum via `yPrev`/`dPrev`, the odd-power exclusion (`Odd d`), and (I2) = (`∃ x ∈ TT, IsTypeV x` ∧ `2 ≤ numSeg TT`). The quantifier order is right, and so is the existence of kappa before the setting. I also checked the constants of the Proposition, from `theorem_I_of_intermediate_bounds` with `Cst.TLP`, `Cst.TM`, `Cst.TM2`, `Cst.Cmean`, `thrLP_of` (Cn = 4Ct+4) and `thrFM`, which combines thresholds by max with Cn = 1: T'_2 = max(400, 8C_A+93, C_0^{-2}, 4T_2+1, 2T_1+24) and C = max(4C_t+4, 6(C_A+C_s)+8) are right.

## Findings (as found in the writer's draft)

### Major

1. **L16a, hypothesis (A1): which hypotheses of R21 are assumed was ambiguous.** The draft said "for every segment instance satisfying its hypotheses". In Lean, `PathPairCorrespondence D C0 CH CA CE1 CE2 Cc := ∀ X : Inst, Conclusion1 D C0 CH CH CH CH CH CE1 CE2 Cc CA X`, and `Conclusion1 := HI ... X → meanKapT ... ≤ C (t+1) N1 / Y`. So the only hypothesis is the window hypothesis (HI). The admissibility clauses of R21.L5 are not hypotheses, yet R21 as printed (P7_S7_d) assumes them. Read the second way, L21 is incomplete: it checks (HI) only (Lean `local_hypothesis_of_global`). *Fix:* state (A1) for every local segment instance (R21.L1), formed with C_E1 and C_E2, that satisfies (HI) of R21.L2 with C_0, C_Ybar = C_de = C_k = C_D = C_b = C_H° and C_c = 4, at depth D(C_A). Say explicitly that the admissibility clauses are not hypotheses.

2. **L17: (F1) sent to the ledger although it can be reconstructed, and the proof leans on the archive.** Lean: `thrLP_of` assembles (F1) from `base_of`, `dle_of`, `D1nn_of`, `four_depth_lt_conductor_of_bounds`, `second_moment_of_columns`, `eps_of`, `lowa_of` and `lowb_of`. Every item is an elementary inequality from (I). The only substantial one, 2D_1 + N e_1 <= D, is a direct estimate using N_1^4 <= k, which follows from (I6) and C_H C_0^2 >= 1. Ledgering it breaks W3, which allows the ledger only for steps that cannot be reconstructed. The draft also justified the thresholds by "The archive proves ..." and ended (F2) with "This is the computation of the archive"; W3 forbids both. *Fix:* prove (F1) in the text, keep (F3)-(F5) in the ledger (item L4) with their Lean thresholds, and delete both phrases.

### Minor

3. **Datum restricted to even n' >= 2.** Lean `Conclusion2` quantifies over every n' : ℕ. The setting (`HidaSetting.two_le`, `.even`) forces n' even and at least 2, so the odd case is vacuous but part of the statement. *Fix:* allow n' >= 1 in the datum and define parity by the representative. Put "n' even, n' >= 2, p prime >= 5" into the definition of a setting, and add a remark.
4. **L6, the step for O: it cites Serre's *Local Fields*.** That is not an Appendix A entry (W3), and the route differs from the archive's. Lean `restOIso` is `QuadraticBasis.oIso`, made of `existsCompatibleRoots_holds` (compatible Hensel roots of a quadratic irreducible mod p), `basisCriterion_holds` (1, θ, w, θw is a basis) and `presentationIso_holds`. *Fix:* replace the step by that argument (Hensel, Nakayama, comparison of bases).
5. **L7(b) cites Fulton-Harris for wd_k(α,0,...,0,-β) = H_k(α,β).** That is not an Appendix A entry. The identity takes three lines, and Lean computes it (`lamAt_flat`, `dimHar` in `restDims_of`). *Fix:* print the computation, B_α B_β (α+β+k-1)/(k-1) on both sides.
6. **L8, a false equality.** "zO^n = Σ_j A_j(O^n)" holds only as ⊆ (zx = Σ_j A_j x). The argument needs only ⊆, as in Lean `blockSplit`, step `hZ`. *Fix:* replace = by ⊆.
7. **L20, wrong display.** d_{φ(A-l,B-l)} and dim^HH/gs_k were written as Π_y(·/gs_k), which divides by gs_k^N. Per `dL`, the correct form is (1/gs_k) Π_y(·). The ratio actually used is correct. *Fix:* correct the display.
8. **L24: the inputs of the discharge are incomplete.** Lean `first_theorem_admitted_closed (h70 : ExtremalProjectorTools) (h : Loc8All)` also uses the extremal projector statement through `tool_statements_hold h70`. It does not use the field p13B of `Loc8All`, which is this theorem; worth saying, because R40 contains p13B (circularity in the blueprint, see the evidence file). *Fix:* say both.
9. **W6, letters with a fixed meaning reused.** The draft wrote u_0 for ⌈(k+1)ℓ_A⌉ (u_0 is a fixed letter), used k_b, k_k, k_a for exponents (k is the rank), and used k as a summation index in L14. *Fix:* rename to \mathsf u_0, ω_b, ω^*, ω_a and i'. Other local reuses (x for vectors, d_λ, r, q) are pervasive in Part VII and were left; see the summary.
10. **Notation not aligned with R01 (P7_S7_a), and a definition duplicated.** R01 writes 𝖶, 𝖰, 𝖮, 𝖪, ι_0, ϖ, 𝗄, HL(e), 𝓡_e, Ar_1, with indices from 0. The draft also redefined "base weight", against C.1.7 (one definition per object). *Fix:* add a dictionary sentence to the conventions and write "Recall (R01) that a weight ...".
11. **Comparison with the formalization written inside proofs** (L23: "Comparison with the formalization"; Theorem: "On the form of the statement"). This is not part of the mathematical argument. *Fix:* move it to a new Remark res:P7.S7.R13.R0 after the Theorem.
12. **L13(b) uses w** (the setting's uniformiser) inside a lemma about an arbitrary DVR. *Fix:* use a general nonzero c ∈ O.
13. **L16, totality convention not stated.** Lean takes â, ℓ_b, u_a, u_b as ⌈·⌉₊ / ⌊·⌋₊ in ℕ (`Dat.a`, `Dat.lb`, `Dat.ua`, `Dat.ub`), with truncation at 0. The draft did not say so. *Fix:* state it.
14. **Ledger L2 gave no reason.** Input (T) of L11 is close to the definitions (letterwise tensor construction in R01), so the ledger should say what is left to check. Lean `restTensor_of` is 72 lines and was not read. *Fix:* add the justification. The entry stays in the ledger.

### Checked and found correct (statement against Lean; proof against the Lean proof or by recomputation)

- **L1:** `FactorsLE`, `RhoGE`, `vLEO` (`vO`, `ramE` give v(p) = 1), `CCL`, `CCL'`, `dL`, `flatW`, `VHH`, `hhDeg`, `AHH`, `beHH`, `dimPol`, `dimHar`.
- **L2:** `RestEdgeCount` (the text proves the exact count, which is stronger).
- **L3:** `RhoLowerBoundLargeConductor`. The cross-term matrix, P' ≡ 1 mod w, the count and the data of LP' were all recomputed.
- **L4:** `RhoUpperBoundSmallDepth` and `nLeD_all` (the (CL, R') variant). Recomputed.
- **L5:** `RestEdge`. Part (a) was reconstructed from the H^0 of R01 (bases of hΛ are hg, and (hg)·F = g·(h·F) for F(gy)). It is consistent.
- **L9:** `RhoSumLatticeMaps` (E_h = N⌈(k+1)ℓ_A⌉; the exponents are right).
- **L10:** `RhoSumLowerBoundEdge`. Recomputed, with v(z') = 3E_h + v(z) <= D + 4E_h.
- **L11:** `ResidueClassCount`, `RestTensor`, `RestOrdBound`. For (B), `DualHeightBasis` with `order = Ar - π` gives the pairing w^{2A-2o-2π} = 1.
- **L12:** `RestCloudMaps`, `dimCl`, `cloudAt`.
- **L13(a):** `LemmaSMat`. The block identities were recomputed.
- **L14:** `cloud_count`. All pairings were recomputed.
- **L15:** `CloudWeightLowerBound`. The factor counts (2k-3), the bounds and the final elementary identity were recomputed.
- **L16:** `Dat.*`, `t0G4` with `RestOddTops`, `kText`, `Inside`, `kapPI`, `kappaMarginBound`, `errorTermBound`, `m0G4`, `depthD`, `kappaZeroExponent`, `lgA`.
- **L16a (A2), (A3):** `admB2`, `admB3`, `WinX`, `CBoundI`. The text uses weaker forms, at c = c_4 only, which is admissible as a hypothesis.
- **L17:** `FactsLP`, `FixedWeightNumericalFacts`, `DensityNumericalFacts` (with `P1`), `MeanKappaNumericalFacts`, `ColumnSpanNumericalFacts`. (F2) was recomputed with C >= 4C_t + 4.
- **L18:** `MidLP`. Attainment of the infimum and the chain L15, L11, L3 were checked.
- **L19:** `KeyIneq`, `keyIneq_of`.
- **L20:** `Avg`.
- **L21:** `MeanX`, `meanX_of`.
- **L22:** `mean_of` (the final bound is (6M + 2/Y)Σ).
- **L23:** `theorem_I_of_intermediate_bounds` and the chain down to `theorem_I_closed_form_holds`.
- **R1:** `AuxBlock8.HypI` (Y = x^{A/2}, Y_b = x^ε/20, c* = 8(D_I + 1), c_cl = ⌊cG⌋), `adm7`, `adm8`.

### Completeness, rules, density

- **Completeness:** the single unit is present, labelled res:P7.S7.R13, with \Origin{F} and a \Lean line. Its 24 lemmas precede it (Split REQUIRED), each with an origin mark and a Lean line. Ledger entries L1 (about 2,500 lines), L3 (about 4,200) and L5 (about 4,000) are justified by size. L4 was overreaching (finding 2), and L2 lacked a reason (finding 14).
- **Density:** acceptable for a research paper. Nothing was found that should be cut as a textbook re-derivation. No proof is too thin, apart from the ledgered items.

## Repair (done in place)

All 14 findings were repaired in `P7_S7_g.tex`; the evidence file has a "REVIEW RESPONSES" section with one line per finding. Rebuilt with `--name P7_S7_g`: OK, 28 pages, **0 undefined control sequences**, 41 undefined references (other sections, expected), 7 overfull boxes (max 93 pt, pre-existing).

Not repaired: the ledger entries L1, L2, L3, L4 ((F3)-(F5)) and L5 remain (they are not reconstructed). Local letter reuses other than u_0 and k_* were left (x for vectors, d_λ, r, q).
