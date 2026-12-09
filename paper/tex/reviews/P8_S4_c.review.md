# Referee report: chunk P8_S4_c (unit P8.S4.R21, "Theorem P")

Files reviewed: `paper/tex/sections/P8_S4_c.tex` and `P8_S4_c.evidence.md` (writer's draft; backup of the draft in `paper/tex/build/scratch_P8_S4_c_referee/P8_S4_c.orig.tex`).
Build of the draft (`build_section.py ... --name P8_S4_c_ref`): OK, 21 pages, 0 undefined control sequences, 5 undefined references (all to other chunks: `res:P8.S4.R12` x4, `res:P2.S4.R01b` x1).

## Unit P8.S4.R21 — verdict: MAJOR (draft); repaired

Completeness: the one unit is present, labelled `res:P8.S4.R21`, with origin mark F and `\Lean` lines. It is printed with 4 definitions (L1–L4), 14 lemmas (L5–L18), the theorem, a remark on the form of the statement and a Ledger remark. The main line of the proof is on the page. The assembly matches the Lean: `herClassesCpt_of_parts`, `thmPActualCpt_of_herClassesCpt` and `thmPFromStepsAll`. I traced the wiring chain from the root `P.CutSE.actual_compact_theorem` myself (thmPActualCpt_of_R -> of_spec -> of_leaves -> HerD.of_stepExp0 -> theorem_P_compact_of_step_density -> HerC.of_outer -> of_stepForm -> of_jf -> of_parts). It is pure wiring, and the parameters A, mm are discarded (`_ _`). So Remark (a), which says the theorem holds without the A, mm hypotheses, is correct.

### (1) Statement
I checked the unfolding of `P5.ThmPActualCpt` against Lean. I read IsData, ThmPOn, TopP, StepP, PosP, SliceIn, CompositeFormulaLevelZero and the JF clause, together with RadSp, DomR, Glev, UWset, Nset, psi/ell/cStd, zetaL, GGl, Gf/Dmin/Zhat/fvec, wCell/w1, resG/Mdim, besselJ, InCC/CCle/CkOn/dLR, IsHaarOn, hsInner/hsVec, form/pairAt/glue, RRform, ph, topDens, act, multiplicationOperator, fsv, Fr.admitted, OnCut, WordOK, Letter, ins/io/lift0/eU/P0/Q0/Rh0/Rht0, TTw, RRw, bT/vlet, Vw/UUiw/Uinv, Tm, tprod/QQi/RRi, bTall, FrameData.plus/minus/d/di/m/DD/l, kapL/wt/wti/tz, Start.frame, ofWord, IsLevelStart, IsStart/IsRTT/IsDet, IsStarLevel, LevelData (the axioms on nab, nabs), IsActualLevel, ActualOps, tL/capL/chatL/chat2L/yv/ybv/xv/xbv/posL/uC/mdim, qminorOp, qmF/capRep/EcRep/unitB/IsFrameOf/CapParam/IsType/IsCRepOn, IsPlace, Par/Par.OK/lo/hi/wid/Ty/rho/xC/qC/sgn, Pr (with the algebra map (λ, λ̄)) and mkP. All of these agree with the printed definitions, and the quantifier order (K depends on S) is right.

- **Finding S1 (major).** The hypothesis "a real-place datum 𝔻" was not defined. The draft said that its other components "do not enter", but `B.RealPlaceData` is a hypothesis of the theorem. Besides z, z', π, π' and μW, μN, μW', it contains a Haar measure μG on G, a section μsec with `IsSection` and a cut-off χ (`ContDiff`, `tsupport ⊆ (1/2,2)`, `∫χ = 1`). The printed statement therefore had an undefined hypothesis. *Fix applied:* L4(f) now defines the datum completely (IsSection unfolded: a smooth map s on {|ζ|² > TT'} into U(H_W) with ⟨s(ζ)z'_W, z_W⟩_W = ζ) and says which components enter.
- Edge conventions: `‖t‖^(-2:ℤ) = 0` at t = 0 was not stated (minor, finding N5). Everything else was explicit (the complex order 0 ≤ w, and ∫ = 0 for non-integrable functions).

### (2) Proof, lemma by lemma
- **L5** (signs on the cut): correct. I redid all the inequalities, including the case k = 1. The route agrees with `P.Interlace.sign_core` / `q_core`, which I read; the draft's evidence said "not read". Minor evidence point, now upgraded to PROOF-READ.
- **L6**: correct (`Fr2.cPos`, `cPosCut` PROOF-READ; the pointers xs_pos and qw_pos are correct).
- **L7**: correct relative to Ledger (2). Minor N7: the distinctness of the polynomials Ξ_ρ was asserted without a reason (Lean: `sep_real`, via `cb_rho_anti`, types strictly decreasing). Fixed in one clause.
- **L8**: correct relative to Ledger (1). Minor N6: the pointer `P.Fr2.cDiag` states the result under the hypothesis Ξ^{-1}(Y) = κ(1/x0) for *all* Y. The Lean proof applies it to a modified start and uses `WordTransvectionCongruences.ofWord_c_congr`. Pointer completed.
- **L9**: (i), (iii) correct. In (ii):
  - **Finding P1 (major, the essential step of (ii) and of (P6)).** The smoothness of 𝒥φ on the good set was presented as routine ("differentiation under the integral sign ... by rapid decay", pointer `P5.Rad.jf_smoothLev`). In Lean, `jf_smoothLev` = `smoothLev_of_ck` + `P.jacquet_derivative_formula` = `bessel_words_of_domain bessel_integral_domain`. Here `bessel_integral_domain : JF.JDom` is a uniform integrable majorant over H_z×N×H_z'×N for g in compacts of G∩Ω⁺ (`jf_jDom_of_nnMaj`, `WeakDominationMajorants.Asm.nnMaj`, 143 lines of LU-factor orbit bounds). φ has compact support but N×N is not compact, so this domination is a real argument, not evident from rapid decay. *Fix applied:* new Ledger item (9) states the domination estimate. The routine pointer now goes only to `P.bessel_words_of_domain` (differentiation under the integral given the majorant).
  - Minor N8: "this set contains w(c)g by the minor formula recalled in (iii)" did not cover Δ_l for l < r. Fixed: Δ_l(w(c)g) = ∏_{b<l} c_b, pointer `P5.Rad.wCell_mem_omPlus`.
  - The `diagonal_inverse_holds` (DInv) pointer is for s₂ ∈ H_{z'}N. The text said N H_{z'}; it now says how Lean applies DInv twice.
- **L10**: correct relative to Ledger (3), (4), but with two major defects in the draft.
  - **Finding P2 (major).** The proof said "by the frame theorem of \cref{res:P8.S4.R12}". R12 as printed (chunk P8_S4_a, `P.start_admissible`) contains only the start conditions for the model start, not `Fr.FrameAll`. The citation is false. *Fix applied:* the frame theorem is cited to Ledger (4). Its statement there is completed (invertibility of F_w and the frame identities used), and Ledger (4) says it is not part of R12.
  - **Finding P3 (major).** "Every entry of F_w, D_w lies in the ⋆-subalgebra ... by induction along the recursion of the frame (pointer `HerA.frameAlg`)" hid a real input. `frameAlg` → `cl_ofWord` calls `P.frame_of_admissible_word` for every tail word, through `l_mem`/`l_eq` (𝓛_w(Y) = Ξ_w^{-1}(Y)·io(𝒢^{-1})·F_w T_w(Y)₂₁ F_w^{-1}). The induction needs this frame identity of the tail word; the recursion alone does not give it. *Fix applied:* the induction step is written out with this identity and the dependence on Ledger (4) is explicit.
- **L11**: (i), (ii) correct; I redid W S_l W^{-1} = S_l U(s) and its starred version. (iii) is correct relative to Ledger (8) (`zeta_entries`, `frame_twist_F`; the identity holds for all families, as stated).
- **L12, L13**: correct (`smooth_extension_of_fourier_decay`, `ext_of_derivCombInt`, `derivCombInt_congr` PROOF-READ; the inversion theorem is cited from Folland 8.26 with the continuity-point argument, which is valid).
- **L14**: statement matches `PTie.LevTransportHer`/`LevTrClauses`/`PBH.Rel` (both components). The consequence follows `form_tr`, `act_tr` and `stepDensCptAll_of_levT`, which I read. Ledger (5) is justified.
- **L15**: matches `HerD.StepExp0`, `step_density_of_square`, `LevelDensitySquareIntegrable`, `dens_int`. Ledger (6) is justified. Minor N9: "radial identities of the spectral operators of \cref{res:P8.S4.R12}" is a false citation, since R12 has no spectral operators. Fixed.
- **L16**: sesquilinearity is correct (`formSesqOfInt`). Minor N10: (a) was filed in Ledger (7), but it is routine. `formIntG_herKc` is 4 lines: K_i ⊆ lcSub (L9(iii)), `RRi_lc`, `int_lc`. It is now one sentence with pointers, and Ledger (7) keeps only (b).
- **L17**: correct (`nonneg_all_levels` PROOF-READ).
- **L18**: correct (`level_integral_formula_step` PROOF-READ; the polarisation identity was checked). Minor N3: "σ-finite (formalized as `sfinite_of_isHaarOn`)": the pointer states s-finiteness. The hypothesis of the lemma is now "s-finite", and the theorem's proof gives the σ-finiteness argument. Minor N4: "the functions below are measurable" was vague. The hypothesis is now stated exactly (TopDensMeas: strong measurability of (c',g) ↦ 𝔡(u,v;c',g) for u,v ∈ K_r^I). In the polarisation, i (a level index in this proof) was also used as the imaginary unit; this is now written as fourth roots of unity.
- **Theorem proof**: (T1)–(T4) and (P1)–(P6) follow `thmPFromStepsAll`, `herClassesCpt_of_parts` and `stepDensCptAll_of_levT` exactly.

### (3) Ledger remarks
Items (1), (2), (4), (5), (6), (8) are genuine real arguments: normal form, Capelli action and self-adjointness, frame theorem, level transport, analytic core, Z-twist. Item (3) wrongly included `t_pres_cpt` (a routine locality argument, 30 lines: differential operators do not enlarge supports); it is now a pointer in L10 (minor N10). Item (7)(a) was routine (see L16). Added: item (9), the Bessel domination (finding P1).

### (4) Rules W1–W12, density
- **Minor N1 (W6/C.1).** k, r (fixed letters) were used for the local parameters of U(r+k,r+1). The sibling chunks P8_S4_a, b, d, e use the sans-serif 𝗄, 𝗋. Also x (x_w, x0), q (frame scalar, q0, q_w), ε (admissibility constant) and μ (a multiplication function; μ_W, μ_N, μ_W') were reused. *Fixed:* 𝗄, 𝗋, 𝗑, 𝗊 replaced k, r, x, q in all math (a tokenizer script restricted to math mode, 292 substitutions; the build is unchanged), ε became ω, μ became ϑ, and μ_W etc. became 𝔪_W etc. Bound indices (j, n, m, a, f) are kept as in the sibling chunks. The letter u in the proof of L6 became η.
- Minor N2: the orientation cited R12 for "the transfer matrix of Capelli-type operators". The actual operators are defined in L2(d) (R12 treats the model start). Reworded.
- No forbidden phrases, no em dashes, no Lean identifiers in printed statements (the `\texttt` names in the Ledger are entry points, as the rule allows), British spelling. The density is appropriate: there is no textbook re-derivation to cut. The L14–L16 proofs are thin, but this is the honest consequence of the Ledger items.

### (5) Build after repair
`build_section.py ... --name P8_S4_c`: OK, 23 pages, 0 undefined control sequences, 0 overfull boxes > 10pt, 5 undefined references (cross-chunk only).

## Findings (before repair)
| id | severity | where | issue | fix |
|---|---|---|---|---|
| S1 | major | L4(f), Theorem | real-place datum (μG, IsSection μsec, χ) undefined although it is a hypothesis | unfolded in L4(f) |
| P1 | major | L9(ii) | Bessel-integrand domination (`JF.JDom`, `nnMaj`) hidden behind routine pointer `jf_smoothLev` | Ledger (9) + pointer to `bessel_words_of_domain` only |
| P2 | major | L10, Ledger (4) | frame theorem cited to R12, which does not contain it | cite Ledger (4); Ledger (4) completed |
| P3 | major | L10 | induction "formalized as frameAlg" uses the frame theorem of tail words (l_eq) | induction step written out with the frame identity, dependence explicit |
| N1 | minor | whole chunk | fixed letters k, r, x, q, ε, μ reused; inconsistent with sibling chunks | renamed |
| N2 | minor | Orientation | Capelli-type operators attributed to R12 | refer to L2(d) |
| N3 | minor | L18, proof of (P5) | σ-finite vs pointer stating s-finite | hypothesis s-finite; σ-finiteness argued |
| N4 | minor | L18 | measurability hypothesis vague | stated exactly |
| N5 | minor | conventions | 0^{-2} := 0 convention not stated | added |
| N6 | minor | L8 Step 2 | cDiag pointer needs global hypothesis on Ξ^{-1} | add `ofWord_c_congr` step |
| N7 | minor | L7 | distinctness of Ξ_ρ unexplained | strict decrease of types |
| N8 | minor | L9(ii) | Δ_l, l<r, not covered by the recalled minor formula | formula given, pointer wCell_mem_omPlus |
| N9 | minor | L15 | spectral operators attributed to R12 | citation removed |
| N10 | minor | Ledger (3), (7) | routine steps t_pres_cpt and L16(a) filed as Ledger | turned into pointers |
