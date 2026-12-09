# Referee report: P8_S5_d.tex (Part VIII, Section 5, chunk 4 of 8): unit P8.S5.R07 "Main row"

Files reviewed: `paper/tex/sections/P8_S5_d.tex`, `paper/tex/sections/P8_S5_d.evidence.md` (writer's draft; a copy is in `paper/tex/build/scratch_P8_S5_d_referee/`).
Build of the draft: `build_section.py ... --name P8_S5_d_ref`: OK, 7 pages, 0 undefined control sequences, 17 undefined references (other sections).

## Unit P8.S5.R07: verdict MAJOR (statement correct; proof correct in its computations, but it cites as "parts of P8.S3.R05" three statements that the paper does not contain)

### (1) Statement: correct

Checked against the Lean, definition by definition.

- First root `Formalism.L2.SG.TheoremS.pbApplied` (read, src): its conclusion is `‖X.K0‖^2 ≤ (1+b^-6) du du'/D*`, i.e. part (b). Second root `PB.MainRow` (read): the five-fold conjunction of part (a). `t_PairBoundFromLocal` (read, GrowthOfBasic.lean:1236-1268) takes `CA, C` from `MainRow` and then `k0` from it unchanged, so a single theorem with parts (a), (b) sharing `C_A, C, k_0` is a faithful merge.
- Quantifier order, all constants (`1 ≤ C4`; `Cthr ≤ CA`, `1 ≤ CA`, `0 ≤ C ≤ CA`; `1 ≤ C0`, `0 ≤ CG`, `4 < CDel`, `0 < cT`, `0 < Cb`, `1 < cT*Cb`): as in Lean.
- `J.SzHyp` = (SH1)-(SH9); `Sz.Glob.Hyp` (12 fields), `Cfg.Ok` (`hm : 2 ≤ m` automatic), `Cfg.Small`, `IsWord`, `Cfg.v/lam/ulast/u/P/q/core/be/cutI/cutIntervalLong`, `supI`, `cutSupLong`, `thrSet`, `xHat`, `lamHat`, `lamPrimeHat` (the `max{0,.}^{1/2} |h|^{i-1}` form is equal to Lean's `sqrt(C B g^{-(2i-2)} κ (CκN/I)^{2(i-1)} (TT')^{-1/2})`, including the edge cases g = 0, I = 0, i = 1 under the stated conventions), `SizeData.Dstar/idxRow/idxCol/rowIdx/colIdx/glCard/dimN/Vand/sfac/VV/dimPi`, `MassRatios`, `LBound` (Σ' 1/(j+1)^M = ζ(M)), `ColumnCount`, `ChoiceOfT`, `FormalDegreeLower` (ep0 = 1/2), `cExp`: all unfolded correctly in (M2), (M3). D*(G) does not depend on (u, T, d_u), as claimed.
- `J.Inst` = (I1)-(I6): `PlacesOf`, `S6.rd`, `LaB/LapB/LadB`, `S6.perLat/liftLat/dualLat/twLat/idl/dd/dualIdl/nuBlock`, `conjZ` (complex conjugation), `thrS`, `thrP`, `supA`, `Sz.lamThreshold`, `Sz.lamPrimeSq`: correct, with the truncated subtractions in the exponents made explicit. `S6.Unram`: correct.
- `PB.RealInputs`, `PB.DensInput`, `PB.RowsInput` (R1-R6), `PB.EnergyLink`, `PB.LocalModel` (4th clause), `PB.MassDataHyp` (= `Pos` + 12 relations; every relation checked field by field against `S3.MassData`), `PB.Link`, `PB.SplitInputs`, `PB.SizeNumbers`, `PB.Terms.RowBig/RowNotScalar/RowNG/RowMain/AbsConv/GGBound`: correct.
- Natural subtraction in `2^(k-2r-2)` and `2^(k-2r-5)`: harmless (DI gives k ≥ 2r+2+f+5, SN gives k ≥ 4r+12).

Minor defects of the statement: see findings 5 to 9 below.

### (2) Proof: every computation is correct; one essential citation is wrong

Read: `t_MainRow` (whole body), `t_PairBoundFromLocal`, `t_RecursionWithDens`, `t_ProductOfEMax`, `recHypScaleTop`, `TC.DomScaleTop/RecHypScaleTop/SumBoundMax/DomMin/scaleTop`, `densChain`, `jn_nonneg`, `sizes_to_recursion`, `global_positive`, `instance_lattice_sums`, `form_gives_theorem_A`, statements of `J.InstLatticeSums`, `Sz.SizesMain`, `J.PoissonStepJoint`, `J.SizesToRecursion`, `J.GlobPositive`, `J.FormGivesMain`, `S3.MainTheorem`.
Redone by hand: the constants (C_A, C, k_0), the series bound of Step 3 (m^{-n} ≤ 4·2^{-n} m^{-2}; Σ_{m=2}^M m^{-2} ≤ 3/4 - 1/M; 12f/2^{n} ≤ 2/3 < log 2), the positivity identity of Step 4, the whole mass computation of Step 6 (identities (i)-(iii) and the final cancellation to (1+δ)e_1 d d'/(Γ_1 D*)), Step 7 and the wiring of Step 8 (tt = (1+3/g_1)^f (1+3/g_2)^f from the bijection τ). All correct.

### Findings (on the writer's draft)

1. **MAJOR (proof, essential inputs mis-cited).** The proof says that "the size statement, the lattice-sum statement for instantiated data and the Poisson summation statements are the parts of \cref{res:P8.S3.R05} so named". P8.S3.R05 (P8_S3_a.tex) contains no such parts: these are conjuncts 10-12 and 13-23 of `globalCores` (`Final.poisson_summation_text`, `jx_poissonJoint`, `jx_poissonStepJoint`, `jx_latticeSumsJoint`, `jx_instSizes`, `jx_instLatticeSums`, `sz_sizesMain`, ...), which `rem:P8.S3.R05.ledger` lists explicitly as "not stated or proved in this section" (real arguments: Poisson summation, lattice-point count, size analysis). Steps 1 and 2 use them at essential points (choice of k_1; (A1), (A12), (A9) for D). The text therefore rests on statements the paper does not prove, while presenting them as available results, and the evidence file says "Ledger entries: None". Fix: state the three inputs precisely in the form used ((L1) `Sz.SizesMain`, (L2) `J.InstLatticeSums`, (L3) `J.PoissonStepJoint`), put them in a Ledger remark of this unit with their Lean entry points and a pointer to the items of `rem:P8.S3.R05.ledger`, and cite them as (L1)-(L3).

2. **Minor (wrong cross-reference).** (M1): "The local model is the property of D defined in \cref{res:P8.S3.R14}". It is defined in \cref{res:P8.S3.R11.D5} ((LM1)-(LM4)); P8.S3.R14 proves it for the tower data of points. Fix: cite R11.D5 and (LM4).

3. **Minor (density: re-derivations of results already in the paper).** Equation (A) of Step 1 is \cref{res:P8.S3.R05.C1}(a); Step 3 re-proves \cref{res:P8.S3.R05.L10}(d) (same hypotheses, same conclusion sd ≤ exp(12f 2^{-(k-2r-2)}) ≤ 2); Step 4 re-proves \cref{res:P8.S3.R05.C1}(b),(c) (scaled top datum, domination, leading domination by max{sd,1}Kr). The writer's own evidence asked the editors to "avoid duplicating the written-out ones", but they are duplicated. Fix: cite R05.L10(d) and R05.C1(c); with C taken to be the explicit constant C_rec of Theorem A as stated in the paper, the |C_⋆| comparisons and the pointer `jn_nonneg` become unnecessary.

4. **Minor (inaccurate sentence in Step 4).** "the kernel support condition and the cutoff property, which only concern pairs at which Kr_{r+1} ≠ 0": the kernel support condition ((A5); `TB.Data.KernelSupport`) concerns Kr_i at every level i ≤ r+1. What is true (and what `recHypScaleTop` uses) is that it concerns only pairs where some Kr_i ≠ 0, and λKr_{r+1} vanishes exactly where Kr_{r+1} does. Becomes moot with fix 3.

5. **Minor (Lean identifiers in the printed statement, W2/W7).** Part (b) prints "the row bounds RowBig(η_1,dd), RowNotScalar(η_1,dd), RowNG(η_2,dd)" and (M8) "GG(i,j)": these are the Lean names `PB.Terms.RowBig`, `RowNotScalar`, `RowNG`, `GG`. In the paper they are (R1), (R2), (R4) and Γ of \cref{res:P8.S3.R01}. Fix: use those.

6. **Minor (notation inconsistent with the defining units, W6).** (M6) re-defines the mass datum with Lean field names (Sig, KV, IntN, IntC, IntOO, glk_p, uk_p, nn_p, gg_p, v_ZZ, v_PP, C_oo, U, n_{0c}, sd_B, tt, dim π, v^a_H) although \cref{res:P8.S5.R06.L1} defines it (Σ, K_V, I_N, I_C, I_O, γ^GL_p, γ^U_p, ν^N_p, ν^G_p, v_Z, v_P, C_∞, λ, n_0, s_d, t(B), v_{H,a}, relations (M1)-(M13), energy link); (M8) re-defines systems of terms instead of using \cref{res:P8.S3.R01.D1} ((S1)-(S6), (R1)-(R4), Γ, 𝖲(Π^sc_1(𝔗_gen))); (M1) re-describes tower data with the field names of R14/R07.L2 without the dictionary to \cref{res:P8.S3.R05.D1} ((A1)-(A15), 𝒦_i, ℒ, ς, υ, α_v). In addition (M2) uses γ_p(Q) for |GL_p(F_Q)| while γ_p is the local ratio of the mass datum, and the scaling factor λ of Step 4 clashes with λ = λ_0∏λ_p of R06.L1. Fix: mass datum and systems of terms in the notation of R06.L1 and R01.D1 (keeping the aliases (MD0)-(MD12) for (M1)-(M13), which P8_S5_h.tex uses), explicit dictionary to R05.D1 for tower data, γ_p(Q) renamed gl_p(Q), no λ for the scaling.

7. **Minor (letter r, C.1).** C.1 fixes r = k+m-1; the unit uses r for the rank parameter of the size configuration (Lean `Sz.Glob.r`, with 2r+2 = `Glob.m`), which at the points of the proof is r_S = m/2-1, not r. P8.S3.R01 and P8.S3.R05 use sans-serif 𝗋 (and 𝖪) for exactly this reason (their convention (5)). Fix: 𝗋, 𝖪 throughout; also j_n, V_t as in R06.L1, R07.L2.

8. **Minor (positivity conditions stated incompletely).** (M6): "(MD0), which include that every number occurring ... is positive". The Lean `S3.MassData.Pos` also requires `0 < al` (the density normaliser α of R06.L1), a number not occurring elsewhere; with "include" the hypothesis set of the theorem is not fully stated. Fix: list (MD0) completely, as in R06.L1 (M1).

9. **Minor (wrong pointer).** Step 6 ends "(formalized, multiplied by tt > 0, as \LeanRef{...mass_formula_constant_one})". `mass_formula_constant_one` proves `S3.MainTheorem`, whose hypotheses are `InKernel`, `InDens`, `InTheoremA`, not the inequality c_0c_0'K_V ≤ n_0(1+δ)e_1 I_N of Step 5; the formal counterpart of Step 6 is `form_gives_theorem_A` (`J.FormGivesMain`), which applies `mass_formula_constant_one` to the modified datum (supdens := e_1, KtopV := K_V/(e_1 n_0)). The computation is written out in full, so the pointer only locates it. Fix: point to `form_gives_theorem_A` (with `mass_formula_constant_one`).

10. **Minor (exposition of totality conventions).** "The first two [y/0 := 0, sup := 0] enter only through the envelopes σ_w, σ^+_w": as a statement about the definitions this is not so (y/0 also occurs in κ, κ_g, h, A_w, Q^{-n}); it is true under the hypotheses of the theorem (v ≥ 1, g ≥ 1, I > 0 for k ≥ k_0, T, T' ≥ 1, positive mass-datum entries). Fix: say so.

### (3) Completeness

The single unit is present, labelled `res:P8.S5.R07`, with origin mark [F] and a `\Lean` line whose first entry is the first root. The draft had no Ledger remark although the proof depends on three unproved statements (finding 1). In the formalization these are conjuncts of `globalCores`, which `MainRow` takes as a hypothesis and `pbApplied` discharges: they are real arguments (Poisson summation on lattices; a lattice-point count in the ideals of a CM field with the smoothed box sum, 70+ declarations; the size analysis behind `sz_sizesMain`, 72 dominated declarations). They cannot be rebuilt inside this unit. A Ledger remark is the right treatment. Items (24), (25) of `rem:P8.S3.R05.ledger` (`jx_sizesToRecursion`, `jx_globPositive`) are routine and are handled here by pointers. Items (26), (27) (`counting_theorem`, `jx_formGivesMain`) are replaced by the computation of Step 6, which is written out in full.

### (4) Rules W1-W12, density

Origin F, follows the formalization; W3 is respected except for finding 1; W6 fails (findings 6, 7); W7 fails (finding 5). Density: Steps 3, 4 and the derivation of (A) re-prove earlier results (finding 3). Steps 1, 2, 5, 6, 8 have the right level of detail. The delegated pointers `sizes_to_recursion`, `global_positive` and `t_PairBoundFromLocal` were checked: their statements say what the sentences say, and their bodies are elementary (monotonicity and the limit of k^{c_exp}; the chain log b ≥ (C_b/2) log k, so k f log b ≥ 2 and Δ ≥ 16; a product over a bijection P ≃ Bool × ι). The pointers `t_RecursionWithDens`, `densChain`, `recHypScaleTop`, `domScaleTop` and `jn_nonneg` are correct but become unnecessary after fix 3.

### (5) Build

The draft builds: 7 pages, 0 undefined control sequences.

## Repair (done by the referee; details in the evidence file, section REVIEW RESPONSES)

All ten findings are fixed in `P8_S5_d.tex`. The new Ledger remark is `rem:P8.S5.R07.ledger`. The other files of Part VIII were not touched. Downstream, `P8_S5_h.tex` (P8.S5.R26) still writes `RowBig/RowNotScalar/RowNG`, `n_{0c}`, `sd_B` and `r` for the size-configuration rank, and `P8_S5_e.tex` writes "Sig". With the repaired unit these read as Lean names or old aliases. The editors should align them; there was no mathematical change.
