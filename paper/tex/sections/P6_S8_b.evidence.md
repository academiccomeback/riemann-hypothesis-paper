# Evidence for P6_S8_b (unit P6.S8.R02; writer)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P6_S8_b.tex`. Compiles: OK, 17 pages, 0 undefined control sequences,
5 undefined references (A.6.2, A.6.5, A.6.7, expected), 11 overfull boxes > 10pt (max 35pt).

## Unit P6.S8.R02 [Origin F | Mode prove | Evidence SR | Ready C | Split REQUIRED]

### Split delivered (lemmas written before the unit)
| label | content | Lean entry points |
|---|---|---|
| res:P6.S8.R02.L1 (definition) | setting: G_ς = U(J), K_ς, 𝔤_ς, weights, K-types, ρ_c, ρ_n, ρ^hol, modes 𝔐, ϱ, 𝗉(B), 𝖾(B), Ad on 𝔭^+, Δ_𝔐, polynomial ring 𝒫, 𝔡_Z, Υ (= OmP), shape functions 𝒮_d, conjugation-derivative span 𝒜, profiles, Koszul data, family φ_s, representations/traces, discrete series with HC parameter, Θ_λ, orbital integrals | UJ, KG, rM, ev, dZ, dM, OmP, bas, adBas, ShapeM, AdSpanM, IsProfile, IsKoszul, famF, IsDS, dsChar, HasOrbInt, HasTrace, repOp |
| L2 | elementary structure of G (ϱ, polar coordinates, closed regular classes, properness, centralisers) | stR, stEB, stExpLow, stExpDeriv, stPolar, isClosed_class_realUJ, isProperOrbit_realUJ, isCompact_cent_of_mem_KG, mem_K_of_conj |
| L3 | non-elliptic lower bound (StNonEll), StConjLow, elliptic orbital integral (StOrbCpt) | stNonEll, stConjLow, stOrbCpt |
| L4 | blow-up limit (StFamBlow + StConst) | stFamBlow, stBlow, stConst_holds |
| L5 | concentration on K (StLim) | stLim, stLim_of, lim1, lim2 |
| L6 | Koszul data with prescribed top term (StAlg) | stAlg, koszulRecursion_solvable_of_product_lemma, weighted_det_divergence_mem_ideal |
| L7 | profiles, family, homotopy, shape (StProfile, StFam, StHomot, StShape) | stProfile_holds, stFam, stHomot, stShape |
| L8 | traces of shape functions (StTr with UFin, RangeShape, RangeK) | stTr, uFin, rangeShape, rangeK |
| L9 | Ad-span invisible to orbital integrals and traces (StOrbAd, StTrAd) | orbInt_adSpan_eq_zero, stTrAd |
| L10 | the K-polynomial P_top = det(Y)^M P det Υ, = F_λ on K; class function; torus value (elementary part of StKData) | stKData_of (parts), BlockForm, OmDet, CoefPoly, TrPoly, ClassFn, GaInt, PhysTor, TorusId, GapNum |
| L11 | index at the K-type Λ: (a) Euler–Poincaré expression [proved]; (b) = 1 for Π, 0 otherwise [proved for s^+s^- = 0; LEDGER for s^+s^- ≥ 1] | maximalCompact_pseudoCoefficientData, exists_type, equiv_of_index, supTrace |
| L11a (remark "Ledger") | what is missing, with entry points | see below |
| P6.S8.R02 | the proposition, assembled exactly as `localPC4_of` | localPC_holds, localPC_of_steps, localPC4_of |
| R1 (remark) | comparison with A.6.5; explicit form; Θ_λ not claimed to be the character | — |

The editors must number L1–L11, L11a, R1 and re-run the order check (labels used: `res:P6.S8.R02.L1` … `res:P6.S8.R02.L11`, `res:P6.S8.R02.L11a`, `res:P6.S8.R02.R1`).

### Root check
First Lean root `GlobalTheory.PsCo.Pc.localPC_holds : LocalPC` (dom 1283); `GlobalTheory.T.localPseudoCoefficientExistence_unitaryGroup : LocalPC` is the same statement (term `localPC_holds`). Confirmed at statement level: LocalPC = ∀ r odd, ∀ ε, ∀ λ ∈ ℤ^r with GapG, ∀ D with IsDS ε λ D, ∀ Haar μ, ∃ f, IsPC' ε λ μ D hD f. The printed proposition is this statement.

### STATEMENT PASS (Lean predicate → meaning in the text)
| Lean | meaning |
|---|---|
| `GlobalTheory.PsCo.Pc.GapG r lam` | λ_α − λ_{α+1} ≥ 100 r^4 (consecutive indices) |
| `Formalism.REAL.UJ ε`, `Jm`, `inUJ` | G_ς = {g : g^*J g = J}, J = diag(±1) (ε a = true ↔ +1) |
| `Formalism.REAL.KG`, `Kset` | K_ς = unitary g commuting with J |
| `Formalism.REAL.muK` | Haar probability on K (`haarMeasure ⊤`) |
| `Formalism.MainNotions.S.IsDS ε lam D` | D strongly continuous unitary irreducible rep on a nonzero Hilbert space, matrix coefficients in L²(G), with a K-type of highest weight `lowK ε lam` = λ + ρ_n − ρ_c (`IsKTypeOf`: finite-dim, K-stable, K-irreducible, contains a weight vector of weight Λ, all weights μ with CDom μ Λ) minimising `vNormSq` = |μ + 2ρ_c|² among K-types |
| `GlobalTheory.Orb.CcMat (ujMat ε)` | f = Φ∘(matrix entries), Φ ∈ C^∞(M_n(ℂ)), compact support on G |
| `GlobalTheory.Orb.IsBiFinite (KG ε) f` | span of f(k g k') finite-dimensional |
| `GlobalTheory.OpTrace.HasTrace T c`, `repOp π μ f` | T trace class (finite sum of products of HS operators) with trace c; repOp = the Bochner operator ∫ f(g) π(g) dμ |
| `IsUnitaryRep`, `IsTopIrreducible`, `IsUnitEquiv` | strongly continuous unitary; irreducible (nonzero, no closed invariant subspaces); unitarily equivalent |
| `GlobalTheory.Orb.IsRegSS (ujMat ε s)` | characteristic polynomial separable |
| `GlobalTheory.Orb.cent s` | centraliser G_γ |
| `GlobalTheory.Orb.HasOrbInt μ s dt f c` | x ↦ f(x^{-1}sx) integrable on Cent(s)\G for the Weil quotient measure (`quotMeas`), integral c |
| `GlobalTheory.HCChar.torusPt ε θ` | γ_θ = diag(e^{iθ}) |
| `GlobalTheory.HCChar.dsChar ε lam θ` | Θ_λ(θ) = (−1)^{s^+s^-} Σ_{W_K} sgn(w) e^{i⟨λ∘w^{-1},θ⟩} / ∏_{a<b}(e^{i(θ_a−θ_b)/2} − e^{−i(θ_a−θ_b)/2}) (`halfDim` = s^+s^-, `compactWeyl` = W_K, `weylDenom`) |
| `GlobalTheory.PsCo.Pc1.*` (Poly, ev, Mode, nMode, rM, rP, dZ, dM, barM, LieU, OmP, detbP, blockAlg, topP, bas, adBas, ShapeM, AdSpanM, IsCutFn, IsProfile, IsKoszul, prev, famF, dMode) | L1 (c)–(f): 𝒫, P(g), 𝔐, 𝗡, ϱ, P_ϱ, 𝔡_Z, 𝔡_ξ (= 𝔡_{E_{βα}}), Z^♭, 𝔤 (LieU ⇔ Z̄ = Z^♭), Υ, det Y, 𝒫_K, P_top, H·P, 𝔡_Z(H·P), 𝒮_d, 𝒜, cut-off, profile, Koszul datum, φ_s, Δ_𝔐 |
| `ReciprocityTheory.ChartRestriction.DS.TRGap.physDet ε k` | det(1 − Ad(k)|𝔭^+), Ad(k)X = k_+ X k_-^{-1} (computed: the matrix δ − k_{aa'} conj(k_{bb'}) on modes) |
| `…TRGap.sDeg` | 𝗌 = #{(a,b) ∈ 𝔐 : b < a} |
| `…TRGap.gaW ε lam` | Λ = λ − ρ_c + ρ^hol, `rhoHol` = (s^-/2 on +, −s^+/2 on −) |
| `…TR.Weyl.rhoK`, `numK`, `wdenK`, `kChar` | ρ_K(a) = #{b > a same sign}; Weyl numerator/denominator for K; character of a K-type |

No Lean identifier remains in the printed statement.

### Disagreements between sketch and Lean (Lean followed)
1. Sketch: "O_s(f) = conj(Θ_D(s))/vol(Cent(s)) at regular elliptic s". Lean: for regular semisimple s with **compact** centraliser and **given** y, θ with y^{-1} s y = γ_θ, the orbital integral is conj(dsChar ε λ θ)/dt(Cent s), where dsChar is Harish-Chandra's explicit formula, not the character of D; nothing says it is the character. Printed as (v) with Θ_λ defined by the formula; Remark R1(3) says the identification is neither stated nor used.
2. Sketch: "f ∈ C_c(U_J(ε))". Lean: f is the restriction of a C^∞ function on M_n(ℂ) and has compact support on G (CcMat), plus bi-K-finite. Printed in (i).
3. Sketch's gap "far from the walls" is the explicit GapG (consecutive differences ≥ 100 r^4), with λ ∈ ℤ^r; oddness of r is used only for integrality (λ_a − (r−1)/2 ∈ ℤ and Λ ∈ ℤ^r).
4. The definition of "discrete series with parameter λ" is the archive's IsDS (with the lowest-K-type minimality clause), printed in L1(h).
5. Lean asserts integrability in (iv), (v) (HasOrbInt includes it); printed ("converges").
6. Notation (C.1 forbids r, ε, f, k, t, q, d as local letters): rank 𝗇 (as C.1 suggests for general unitary groups), signature ς with counts (s^+, s^-) (C.2), test function φ_Π, K-elements κ, scale parameter s, degree 𝖽, profile ϑ, matrix Υ (instead of Ω, which is the CM period macro), 𝒜 → 𝒜 written \mathscr A (𝒜 is the inert count), shape spaces \mathscr S_𝖽 (\mathcal S is the supply). PROPOSAL TO THE EDITORS: adopt these locally for P6.S8 (also needed by P6.S8.R03).

### Lean declarations read
PROOF-READ (body read and the text follows it):
- `GlobalTheory.PsCo.Pc.localPC_holds` (term), `GlobalTheory.T.localPseudoCoefficientExistence_unitaryGroup` (term), `GlobalTheory.PsCo.Pc1.localPC_of_steps`, `GlobalTheory.PsCo.Pc1.localPC4_of` (full; the proposition's proof follows it step by step: key trace identity, non-elliptic step with t = 1 + 2/R, elliptic step with the constant-in-t argument), `eq_of_const_of_tendsto`, `injective_of_regSS`, `dMode_ne_zero`, `torusPt_mem_KG`.
- `GlobalTheory.PsCo.Pcd.stLim`, `stLim_of`, `lim1`, `lim2`, `fam_cs`, `famF_eq_zero`, `iter_zero` (full) → L5.
- `GlobalTheory.PsCo.Pcd.stFamBlow`, `GlobalTheory.PsCo.PcdSFB.stFamBlow_of`, `stBlow` (full bodies; helper lemmas `blow_bound`, `scale_int`, `diag_int`, `blow_pt` STATEMENT-READ through their use) → L4.
- `GlobalTheory.PsCo.Pc1.A.stAlg` (full), `GlobalTheory.weighted_det_divergence_mem_ideal` (full) → L6 Steps 2–3; `koszulRecursion_solvable_of_product_lemma` (dependency list and definitions of the pencil `Zm`, `JL`, `JM`, `pencilConstantPartMatrix`, `dualNumberFactorsProduct`, `pencilDeterminantWeight` read; body not read line by line — my Step 3 reconstructs it: pencil μΥ + B^0, dual numbers λ_i, coefficient of λ_1⋯λ_L).
- `GlobalTheory.PsCo.Pc1.Homot.stHomot`, `scF`, `deriv_scF`, `iter_scale` (full) → L7(d).
- `GlobalTheory.PsCo.Pc1.stProfile_holds` (full) → L7(a); `GlobalTheory.PsCo.Pc1.stFam` (full) → L7(c); `GlobalTheory.ShapeSmoothFinite.stShape` (term).
- `GlobalTheory.PsCo.NonEll.stNonEll`, `isCompact_cent_of_conj`, `isRegSS_conj` (full) → L3(a).
- `GlobalTheory.PsCo.Pcd.stConjLow` (lines 572–611 read; last 13 lines not read; same route as L3(b): properness, centraliser ⊂ K, positive minimum on a compact set).
- `GlobalTheory.PsCo.Pc1.stOrbCpt` (term) → L3(c).
- `GlobalTheory.PsCo.Pc1.orbInt_adSpan_eq_zero` (full) → L9(a).
- `GlobalTheory.PsCo.Pc3.stTr`, `stTr_of_range_steps`, `sum_inner_integral_eq` (full) → L8; `GlobalTheory.PsCo.Pc3.uFin`, `uFin_of'`, `GlobalTheory.PsCo.PcEF.UF.irrepAveragesFinDimSmooth_of_kTypes_and_polyAverages`, `typesIn_fd` (full) → L8 (they use admissibility `GlobalTheory.PsCo.TrAdm.isAdmissibleSub_top` and smoothness of K-finite vectors `CompanionTheory.D.gk.HC.mem_smD_of_isKFin`, both quoted from A.6.2).
- `GlobalTheory.PsCo.Pc3.stTrAd` (term), `GlobalTheory.T.maximalCompact_pseudoCoefficientData` (term), `GlobalTheory.PsCo.Pc1.maximalCompact_pseudoCoefficientData'` (term), `GlobalTheory.PsCo.PcEF.stKData_of` (full) → L10, L11; `GlobalTheory.PsCo.PcEF.exists_type` (full: compact case via CptCase+SchurOne, general case via supTrace), `GlobalTheory.PsCo.PcEF.equiv_of_index` (full, as a composition of the ingredient Props), `trace_eq_of_mem` (full), `GlobalTheory.PsCo.PcEF.eq_discreteSeries_of_lowestKType_casimir` (top level only: `arb_datum`, `data_closGen_eq_top`, `data_unitary_equiv` not read).
STATEMENT-READ:
- All twelve step predicates `StAlg, StProfile, StFam, StHomot, StLim, StShape, StOrbAd, StOrbCpt, StNonEll, StTr, StTrAd, StKData`; the sub-steps `StEB, StR, StPolar, StExpLow, StExpDeriv, StConjLow, StBlow, StConst, StFamBlow, Repro, UFin, RangeShape, RangeK, TraceSum, ConjDeriv, PolyVec`; all K-data ingredients `OmDet, ClassFn, GaInt, ToKType, VdmSplit, PhysTor, NumShift, RangeFD, BuildY, StrKer, StrIdx, HWVec, CoordFD, CasCoord, AlgDatum, CptCase, GapNum, TorusId` (PcEG) and `BlockForm, CoefPoly, TrPoly, AvgMap, SchurOne, SumTypes, PolyAvg, DatumEquiv, MatRep, PolyOnK, trK, IsKIrr, dD, tor` (PcEF); `physDet, IsPhys, sDeg, sModes, gaW, rhoHol, casVal, rho, StdGap, Gap3, GapAtLeast, thrStar, S7.q0, pOf`; `rhoK, numK, wdenK, kChar`; `dsChar, wtVal, weylDenom, compactWeyl, halfDim, weylDenom_mul`; `IsDS, IsURepOn, IsIrredOn, IsSqIntOn, IsKTypeOf, IsKStableOn, IsWtOn, CDom, lowK, vNormSq, rhoC, rhoN, nsq, root`; `HasOrbInt, HasQuotInt, quotMeas, quotInt, IsQuotMeasure, conjFn, cent, IsRegSS, CcMat, CcSmooth, matCoord, ujMat, ujRep, repVia, IsBiFinite, IsUnitEquiv, IsProperOrbit, HasTrace, IsTraceClass, trace, stdBasis, repOp, IsRepOp, IsUnitaryRep, IsTopIrreducible, IsSubrep`; `isClosed_class_realUJ`, `isProperOrbit_realUJ` (statements and the one-line terms), `GlobalTheory.psco_t_core` / `GlobalTheory.PsCo.Pc1.A.core` (statement; identical to Step 2 of L6), `ReciprocityTheory.ChartRestriction.DS.TRGap.supTrace` (statement and first 30 lines of the proof).

### Steps where the written proof is my own reconstruction (Lean body not read) — INFERRED route, statement matches
- L2(a) (`stR`, `isCompact_offDiag_sublevel`, `offDiag_zero_iff_mem_K`): own block-matrix proof (‖g‖² = 𝗇 + 4ϱ(g)).
- L2(b) (`stEB`, `stExpLow`, `stExpDeriv`): own (series for the +− block of exp 𝗉(B)).
- L2(c) (`stPolar`, dom 22; `indefiniteUnitaryGroup_haar_isMulRightInvariant`): unimodularity by the invariant trace form (own); polar formula QUOTED from the polar decomposition of self-adjoint real algebraic groups (Knapp, Lie Groups Beyond an Introduction, Prop. 1.143 — reference number to verify) plus the density argument.
- L2(d) (`isClosed_class_UJ`, `isProperOrbit_of_isClosed`): own proof of closedness via eigenline signs; properness via the homeomorphism theorem for homogeneous spaces (Helgason, DG/LG/SS, Ch. II Thm 3.2 — to verify). Different route from the archive (not read).
- L2(e) (`isCompact_cent_of_mem_KG`, `mem_K_of_conj`, `mem_K_of_rM`): own (the J g J argument).
- L7(b) (`cutoffPolynomial_conjugation_deriv_mem_shapeSpan`, `mem_ccMat_and_isBiFinite`) and the decomposition E_{βα} = Z_1 + iZ_2 (`conjugationDerivCutoffPolynomial_mem_unitarySpan`): own.
- L8 (`rangeShape`, `rangeK`, `hasTrace_sum_inner_of_range_le`, `finDimStable_isSumOfKTypes`): own Peter–Weyl/Schur argument; admissibility and smoothness of K-finite vectors QUOTED (A.6.2; the archive proves them).
- L9 (`hasOrbInt_zero_of_hasDerivAt_conj`, `stTrAd_of`, `conjDeriv`): own; the trace computation matches the statement of `ConjDeriv` (derivative at 0 of Σ⟨e_j, x(t) A y(t) e_j⟩ is 0).
- L6 Step 1 (`dM_block_entries`, `dM_comm`, `dM_detbP_eq_zero`, `piola_identity_adjugate_divergence_free`, `derivation_det_eq_double_sum_adjugate_entry`): own computations; Step 2 follows `weighted_det_divergence_mem_ideal` (PROOF-READ).
- L10 (`maxCompactPolynomial_blockTimesConjDetPower`, `modeMatrixDet_eq_adjointDet`, `coefPoly`, `trPoly`, `adjointDetTrace_classFunction`, `harishChandraWeight_integral_dominant`, `adjointDet_onCompactTorus`, `torusId_full`, `gapConditions_of_largeGaps`): statements read, proofs own; Weyl's character formula for U(s^+)×U(s^-) QUOTED (Knapp, Thm 5.113 — number to verify; the archive proves it, `ReciprocityTheory.ChartRestriction.TR.Weyl.weyl`, dom 84). Computed: OmDet's Q is det(X_{++})^{s^-}; det Υ(κ) = det(κ_+)^{−s^-} physDet(κ).
- L11(a) (Euler–Poincaré expression of the trace): own reformulation (Lean works with the integral directly); proved by Schur orthogonality and admissibility.
- L11(b), case s^+s^- = 0: own via Schur orthogonality (Lean: `CptCase` + `SchurOne`, statements read).

### Results used that are not in the unit's deps
- A.6.2 (Harish-Chandra admissibility of irreducible unitary representations; smoothness of K-finite vectors) — in L8, L11.
- A.6.7 (Schur orthogonality; Peter–Weyl) — in L8, L10, L11. Weyl's character formula and the theorem of the highest weight for U(s^+)×U(s^-) (textbook, quoted by name).
- Textbook facts quoted by name: Weil's quotient-measure formula (Folland, Thm 2.49 — to verify), polar decomposition (Knapp), homogeneous-space homeomorphism theorem (Helgason), Stone–Weierstrass, Jacobi's formula, dominated convergence.
Deps listed but NOT used: P3.S4.R02 (a point), P5.S2.R10, P5.S2.R11 (Weyl modules over ℤ), A.8.5 — false dependencies (index noise); A.6.5 is cited only in Remark R1 for comparison, not used.

### LEDGER (Appendix D entry)
- **What is missing:** Lemma L11(b) for s^+ s^- ≥ 1, i.e. for an irreducible unitary π of U(s^+,s^-), 𝗇 odd, λ with the gap: Σ_i (−1)^i dim Hom_K(W_Λ, ∧^i 𝔭^+ ⊗ H_{π,K}) = (−1)^𝗌 if π ≅ Π and = 0 otherwise (Λ = λ − ρ_c + ρ^hol). Equivalently: tr ∫_K F_λ(κ) π(κ) dκ = δ_{π≅Π}. This is the only gap in the proof of P6.S8.R02; all other steps are proved in the text.
- **Lean entry points:** `GlobalTheory.T.maximalCompact_pseudoCoefficientData` (dom 751) → `GlobalTheory.PsCo.PcEF.stKData_of`; for Π: `GlobalTheory.PsCo.PcEF.exists_type` → `ReciprocityTheory.ChartRestriction.DS.TRGap.supTrace` (dom 271; uses `arb_datum`, `data_closGen_eq_top`, `kType_clause`, `ker_D_eq_kLowSpan`); for π ≇ Π: `GlobalTheory.PsCo.PcEF.equiv_of_index` with ingredients `RangeFD` (`rangeFD_closed`), `BuildY` (`casimirScalar_stableSumSpace`), `StrKer` (`supertrace_carriedBy_diracKernel`), `StrIdx` (`StrIdx_proof2`), `AvgMap` (`tracePairing_nonzero_intertwiner`), `HWVec` (`intertwiner_preserves_highestWeight`), `CoordFD` (`fockCoordinates_span_finiteDimensional`), `CasCoord` (`casimirValue_highestWeightCoordinates`), `AlgDatum` (`highestWeightKernel_lowestType`), `DatumEquiv` (`eq_discreteSeries_of_lowestKType_casimir`), `CasScal` (`GlobalTheory.HcPort.casimirActsByScalar_indefUnitary`), `MatRep` (`unitaryRep_upq_matrixFunction`). Their dominance sizes are small individually (shared subtrees; reach large). Census estimate for a full write-up of this step: most of the 25 pp.
- **Classical counterpart (orientation only, not used, refs to verify):** Dirac cohomology / Dirac index of discrete series (Huang–Pandžić), Parthasarathy's Dirac inequality, Vogan's characterisation of discrete series by lowest K-type and infinitesimal character, Vogan–Zuckerman / Salamanca-Riba for unitary representations with strongly regular infinitesimal character. A reduction (origin R) along these lines would need a written argument; the blueprint note anticipates it.

### Other notes for the editors
- The label `res:P6.S8.R02.L11a` is a Remark titled Ledger (numbered as a remark); `res:P6.S8.R02.R1` a closing remark.
- The constants 100𝗇^4 enter only through: strict decrease, integrality, |λ_a − λ_b| > max(𝗇 s^+ s^- + 1, 16𝗇 min(s^+,s^-) + 8√(2 min(s^+,s^-)), 𝗇 − 1) for ς(a) ≠ ς(b) (`GapNum`), used only inside the ledgered step.
- P6.S8.R03 (next unit) uses this proposition's (v) and Θ_λ as defined in L1(h).

Page count reported by the harness: **17**.

## REVIEW RESPONSES (referee P6_S8_b, repaired in place)

Review: `tex/reviews/P6_S8_b.review.md`. Recompiled as `P6_S8_b`: OK, 18 pages, 0 undefined control sequences, 5 undefined references (A.6.2, A.6.5, A.6.7, expected), 5 overfull boxes > 10pt (max 21pt).

1. [blocker] L11(b) for s^+s^- >= 1 (ledger L11a): NOT REPAIRED. The step is fully formalized (`maximalCompact_pseudoCoefficientData` -> `stKData_of`: `exists_type`/`supTrace` for Pi, `equiv_of_index` with `RangeFD`, `BuildY`, `StrKer`, `StrIdx`, `AvgMap`, `HWVec`, `CoordFD`, `CasCoord`, `AlgDatum`, `DatumEquiv`, `CasScal`, `MatRep` for pi not equivalent to Pi), so a write-up following the Lean is possible (about 15 to 20 pp.). The ledger remark now says so explicitly.
2. [minor] L11a list of gap uses: fixed. Entry point (1) now carries its bound |lambda_a - lambda_b| > max(n s^+s^- + 1, 16 n min(s^+,s^-) + 8 sqrt(2 min(s^+,s^-))) (`thrStar`, `S7.q0`, `GapNum`), and the sentence on the uses of the gap is corrected (outside the missing step the gap only gives dominance of Lambda in L10).
3. [minor] L2(c) second polar formula: fixed to the Lean form (same J in both formulas, `StPolar`). Added the statement J(-B) = J(B) with its proof: uniqueness of the continuous density, and conjugation by J_sigma in K, which sends e(B) to e(-B) and preserves dg and dkappa. The proof of L5(2) now uses J(B).
4. [minor] L5 statement, w with two meanings: fixed (c := J(0) * integral of theta^(N)(|B|^2) dB).
5. [minor] C.1 letters: fixed by renaming. Basis indices j -> ell (L1(g), L8, L9(b)); a_ij, x_ij -> c_{ell ell'}, y_{ell ell'} (L9(b)); L4 d_x, index x -> omega_xi, xi in iota, m -> omega_0, r_0 -> delta_0, T -> S_0; L3(b) m_delta -> M_delta; L6 u, eta, q_xi -> U, V, Q_xi (this also removes the clash of eta as vector and index in Step 2), m_i -> X^(i); L10 m_alpha -> lambda^sharp_alpha; L11 m_tau(pi) -> [H_pi : tau]; L2(b) k -> ell; L2(d) z_j, x_k, u_0 -> z_{i'}, y_ell, v_0; L2(e) u -> kappa_1; L7(a) theta_k -> theta_i; L8 f_l, l, u -> F_y, y, v'. Every changed formula was re-derived.
6. [minor] L4, N redefined: fixed (N_iota := #iota; L5 applies it with iota = M, so N_iota = N).
7. [minor] Proposition (v), regularity of theta: fixed (parenthesis added).
8. [minor] L10, theorem of the highest weight: citation added at the definition of tau_Lambda (Knapp, LGBI, Thm 5.110; number to verify, like the writer's Thm 5.113).
9. [minor] Proposition Step 1, psi_s: fixed. psi_s = c^{-1} phi_s is now a function on M_n(C), phi_Pi = psi_1 restricted to G, and psi_1 - psi_s lies in A.
10. [minor] W3 textbook citations outside Appendix A (Folland 2.49, Knapp 1.143 / 6.31, Helgason II.3.2, Knapp 5.110 / 5.113, Stone–Weierstrass): NOT REPAIRED. This needs Appendix A entries (blueprint is read-only for me), and the theorem numbers must be checked against the books.
11. [minor] U(s^+,s^-) undefined: fixed (L1(a) now says that G_sigma is U(s^+,s^-)).
12. [minor] Overfull boxes: reduced from 11 (max 35pt) to 5 (max 21pt) by displaying long formulas (L2(c), L6 Step 3, L7(b), L8, L10, Proposition Step 4).
Also added in L1(g): the trace sum converges absolutely and does not depend on the basis (Lean's `trace` is a tsum over one chosen basis).
Referee verification: the writer's own proof routes (L2, L7(b), L8, L9, L10, L11(a)) were checked step by step against their statements and the Lean statements. Their evidence status is "own route, referee-verified".

## CLOSURE (closing editor, job P6_S8_b)

Rebuilt as `P6_S8_b_close`: OK, 30 pages (was 18), 0 undefined control sequences, 8 undefined references (res:A.6.2, res:A.6.5, res:A.6.7: other files, expected), 5 overfull boxes > 10pt (max 21pt, all in text that existed before this pass).

### Ledger remark res:P6.S8.R02.L11a (one item): L11(b) for s^+ s^- >= 1. Kind (4), REAL ARGUMENT, written. No Ledger remains in the file.

The item had two halves (trace = 1 for Pi; trace = 0 for pi not equivalent to Pi). Both are now proved in the text through seven new results placed before L11 (labels res:P6.S8.R02.L12 to L18) and a rewritten proof of L11(b). The label L11a is kept (the Appendix D table in P16_S13_a cites it) on a remark that now describes the route of the formalization and where the gap is used.

All Lean names below are in `ReciprocityTheory.ChartRestriction.DS` unless a namespace is written.

| new result | content | Lean entry points | evidence |
|---|---|---|---|
| L12 (definition) | unitary (gl_n, sigma)-modules; Cas, Cas_K; K-highest weight vectors; K-types; smooth vectors and E^pi; exterior algebra of p^+, operators S, weights wt(S), M^-, Psi_S; the operator D = D^+ + D^- | IsGlRep, IsInfUnitary, casimir, casimirK, casVal, casValK, rho, IsKHWVec, IsKStableSub, IsKIrrHW, kLowSpan, genSub, smD, smE (exists_smoothDerived), IsDerivedOn, Fock, cpFock, cmFock, sgE, diagE, dOp, dOp', GlobalTheory.PsCo.PcEF.dD, gradT, physicalSubspace, tform, fockWt, modeWt, TRGap.sModes, TRGap.IsPosNC, TRGap.phSum, TRGap.gcPh, S7.SmoothOnGV, IsSmoothVecU | every definition unfolded with `rhq.py src` (bodies read) |
| L13 | (a),(b) K-types in a unitary module; (c) the module of smooth vectors, K-finite vectors, the Casimir scalar; (d) D symmetric, odd, K-equivariant; (e) 2 D^2 = -Cas + Cas_K(diag) - 2 sum rhoHol(a) E(diag)_aa, and its consequences | two_D_sq (STATEMENT-READ; checked numerically, see below), two_D_sq_khw (STATEMENT-READ), GlobalTheory.PsCo.PcEF.casimirValue_highestWeightCoordinates = CasCoord (PROOF-READ), tform_D, TRGap.gradT_D, dOp_comm_diagE, dOp'_comm_diagE, casimir_comm, casimirK_khwVec, exists_khw, kLowSpan_kIrrHW, isInfUnitary_of_isDerivedOn, isKStableSub_of_kStable, kStable_of_isKStableSub (all STATEMENT-READ), isDerivedOn_smE (source read), GlobalTheory.HcPort.casimirActsByScalar_indefUnitary = CasScal (PROOF-READ) | (a) to (d): own short proofs, statements match the Lean statements; (e): the identity is delegated, its consequences are proved in the text as in CasCoord |
| L14 | (a) wt(S) = rhoHol - rhoN + <Psi_S>; (b) the coordinate of a K-highest weight vector at a set S of minimal <wt(S), varpi> is a K-highest weight vector; (c) the extremal (PRV) vector in W tensor wedge^s p^+ | khw_extract (PROOF-READ lines 113 to 151: the choice of s by Finset.exists_min_image of dot (fockWt t) lam and the diagonal part; the rest of the body not read, the proof on the page is complete by itself), TRGap.gc_wt_eq (STATEMENT-READ), TRGap.exists_nonzero_physical_highestWeight_vector_tensFock (PROOF-READ), HW.parthasarathy_tensor_matrix (STATEMENT-READ), TRGap.lf_dom_block (PROOF-READ), TRGap.line_deg (STATEMENT-READ) | (b) is stated in a stronger form than khw_extract (every minimal S, not only one); said in the text. (c): own proof (duality and the Cartan component); the Lean proves the PRV statement by its own route (not read) |
| L15 | Dirac inequality: (a) the extremal vector for a K-type of highest weight Lambda_0 - <Psi> and the value of 2 D^2 on it; (b) no such K-type with Cas = cas(lambda) if Psi is non-empty | TRGap.dirac_sharp (PROOF-READ, whole body), TRGap.Gap3 (definition), TRGap.dirac_block (STATEMENT-READ; a proof of the block condition is on the page), kernel_lemma (STATEMENT-READ; proof on the page), two_D_sq_khw, tform_D | follows dirac_sharp step by step |
| L16 | layers L_i above V; (a) new K-highest weight vectors in L_{i+1} have weight Lambda_0 + (i+1 noncompact roots) and cas_K >= cas_K(Lambda_0) + 2(i+1)(h - n + 1); (b) multiplicity one of Lambda_0 in U V | khw_lowK_mem, k_highest_weight_layer_decomp, khw_layer_succ_bound, bochner_ineq, phi_Wm_position, phi_Wm_last, phi_one_Wm (all PROOF-READ, whole bodies), lift_layer, position_perp, layer_khw_decomp, crossOp_position_bound, casimirK_bAct, factorCasimir_nonneg, Wm_khw, khw_big_weight, khw_lowK_sub_root_eq_zero, genSub_eq_iSup_layer (STATEMENT-READ), definitions layer, Wp, Wm, crossOp, bAct, slice, IsNCSum, casValK (read) | the chain of the text is the chain of the Lean (lift to the tensor layer; the negative part of p tensor V is killed by multiplication; all slices are positive; Casimir inequality). Two sub-steps are own computations, consistent with the Lean statements: the eigenvalue of the cross operator on the K-type Lambda_0 + e_a - e_b (Lean: crossOp_position_bound, Wm_khw; proofs not read), and the vanishing on the negative part, derived in the text from L15(b) with one root (Lean: phi_one_Wm uses the one-root lemma khw_lowK_sub_root_eq_zero, whose proof was not read). The proof in the text uses the gap only through h > n - 1; the statement keeps the Lean hypothesis h > n s^+ s^- + 1 |
| L17 | Cas = cas(lambda) on the smooth vectors of a discrete series with parameter lambda | casOnSmooth_of_isDS, casOnDatum_of_isDS, casOnSmooth_of_copies, arb_datum (PROOF-READ, short terms), cf_no_of_vogan (STATEMENT-READ), casimir_eq_casVal_of_no (PROOF-READ, first 60 of 131 lines: lowFock_exists, then dOp x = 0 and dOp' x = 0 by tens_khw_vanish, then two_D_sq), CasOnSmooth (definition) | own variant of the Lean route: the Lean shows D^+ z_0 = 0 and D^- z_0 = 0 separately from the absence of the K-types Lambda_0 - root in L_1, which it deduces from the minimality clause of IsDS; the text shows D z_0 = 0 in one step from the minimality clause and L14(b). Said in the text |
| L18 | rigidity: an irreducible unitary pi with a K-type Lambda_0 in its smooth vectors on which Cas = cas(lambda) is equivalent to every discrete series with parameter lambda | GlobalTheory.PsCo.PcEF.eq_discreteSeries_of_lowestKType_casimir = DatumEquiv, data_unitary_equiv, data_closGen_eq_top, rigid_universal, rigid_orth, rigid_orth_genSub, rigid_orth_closure, rorth_functional_eq_zero, closGen_stable (all PROOF-READ, whole bodies), exp_apply_mem_topologicalClosure (PROOF-READ body; orbit_hasSum_taylor not read), KTypeIsomorphism.exists_phi, KTypeIsomorphism.gns_extend, KTypeIsomorphism.closGen_le_span (STATEMENT-READ or seen through their use) | follows the Lean: direct sum, diagonal and antidiagonal copies of V, the functional argument, analytic continuation along one-parameter groups after the polar decomposition, GNS. The analyticity is quoted from A.6.2(a) (the Lean proves the Taylor expansion itself) |
| proof of L11(b) | Step 1 (reduction of the trace to the supertrace on the highest weight vectors of weight Lambda in ker D), Step 2 (pi not equivalent to Pi), Step 3 (Pi) | GlobalTheory.PsCo.PcEF.stKData_of, exists_type, equiv_of_index (PROOF-READ, whole), casimirScalar_stableSumSpace = BuildY, StrIdx_proof2 = StrIdx, supertrace_carriedBy_diracKernel = StrKer, highestWeightKernel_lowestType = AlgDatum (PROOF-READ, whole), TRGap.str_eq_str_ker (STATEMENT-READ), TRGap.supTrace (PROOF-READ, lines 75 to 214 of 219), TRGap.ker_D_eq_kLowSpan (PROOF-READ, whole body), TRGap.kType_clause, Lap.LemK.lowestKType_casimir_cone (STATEMENT-READ and first 60 lines), GlobalTheory.PsCo.PcEG.GapNum, RangeFD, AvgMap, HWVec, CoordFD, MatRep (STATEMENT-READ) | Step 1 is reorganised (admissibility and the space of highest weight vectors of weight Lambda, instead of the Lean's finite-dimensional D-stable space Y); Step 2 is equiv_of_index; Step 3 replaces the Lean's determination of the whole kernel of D (which needs the root-cone lemma and the threshold thrStar) by the determination of its highest weight vectors of weight Lambda, which needs only L14(b), L15(b), L16(b), L17. The remark L11a records these differences |

Numerical check (scratch file `build/scratch_close_P6_S8_b/check_dirac.py`): the identity of L13(e), the commutation of D with the diagonal compact operators, wt(M^-) = rhoHol - rhoN, the vanishing of the lowering operators on e_{M^-}, and the fact that rhoC - rhoHol is a permutation of rho were verified by machine for the signatures (+,-), (+,-,+), (-,+,+), (+,-,-,+), with E the action of gl_n on C^n tensor C^n. All exact.

What leaned on the Ledger: the last paragraph of the proof of L11 was replaced by the complete argument, and the first sentence of the proof of the Proposition (the reservation) was removed; (ii) and (iii) of the Proposition are now proved without reservation.

Length: the guide was about 7 added pages; 12 were added (the definition and seven results with their Lean lines take 11, the proof of L11(b) one more). The referee's estimate for this step was 15 to 20 pages.

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)
- `ReciprocityTheory.ChartRestriction.DS.casimir_comm` (STATEMENT-READ): Cas commutes with every E_ab; a commutator computation.
- `ReciprocityTheory.ChartRestriction.DS.exists_khw` (STATEMENT-READ): a non-zero finite-dimensional K-stable subspace contains a K-highest weight vector; the argument (maximal weight) is printed.
- `ReciprocityTheory.ChartRestriction.DS.kLowSpan_kIrrHW` (STATEMENT-READ): the K-span of a highest weight vector is irreducible when finite-dimensional; the argument is printed.
- `ReciprocityTheory.ChartRestriction.DS.isDerivedOn_smE` (source read) and `ReciprocityTheory.ChartRestriction.DS.isInfUnitary_of_isDerivedOn` (STATEMENT-READ): the smooth vectors form a unitary module; differentiation of the unitarity relation, printed.
- `ReciprocityTheory.ChartRestriction.DS.isKStableSub_of_kStable` and `ReciprocityTheory.ChartRestriction.DS.kStable_of_isKStableSub` (STATEMENT-READ): for finite-dimensional subspaces of smooth vectors, invariance under the connected group K equals stability under its Lie algebra; standard, no idea in it.
- `GlobalTheory.HcPort.casimirActsByScalar_indefUnitary` (PROOF-READ): the Casimir operator is a real scalar on the smooth vectors of an irreducible unitary representation; the argument (scalar on K-finite vectors, symmetry, density) is printed.
- `ReciprocityTheory.ChartRestriction.DS.dOp_comm_diagE` and `ReciprocityTheory.ChartRestriction.DS.dOp'_comm_diagE` (STATEMENT-READ): D^+ and D^- commute with the diagonal compact operators; computation with the gl relations and the anticommutation relations.
- `ReciprocityTheory.ChartRestriction.DS.two_D_sq` (STATEMENT-READ; 70 lines, dom 29; checked numerically): the formula for 2 D^2, a polynomial identity in the generators obtained by expanding and reordering. The formula itself, which carries the argument, is on the page; only the bookkeeping is delegated.
- `ReciprocityTheory.ChartRestriction.DS.HW.parthasarathy_tensor_matrix` (STATEMENT-READ): the PRV statement. Not a delegation of an argument: a complete proof is printed (own route); the pointer records that the Lean proves it directly.
- `ReciprocityTheory.ChartRestriction.DS.exp_apply_mem_topologicalClosure` (PROOF-READ): the Taylor expansion along one-parameter groups. In the text the analyticity is quoted from A.6.2(a); the pointer records the Lean's own proof.
- `ReciprocityTheory.ChartRestriction.DS.KTypeIsomorphism.gns_extend` (STATEMENT-READ): equal Gram matrices of two total families give a unitary operator; the argument is printed in one sentence.
- `GlobalTheory.PsCo.PcEF.gapConditions_of_largeGaps` (its statement GapNum read): the gap 100 n^4 implies the gap conditions; the arithmetic is printed.

### Editors' items of this evidence file
- "The editors must number L1 to L11, L11a, R1 and re-run the order check": not about the printed text. Labels kept; the new labels L12 to L18 were free in label_index.tsv; L12 to L18 stand between L10 and L11 and do not use L11. Dismissed here (index to be regenerated by the editors).
- "PROPOSAL TO THE EDITORS: adopt these [letters] locally for P6.S8": the file already uses them; the new text follows them (none of the fixed letters of C.1; the Casimir operator is written Cas, not Omega, which is the CM period). Nothing to apply.
- Review finding 10 (textbook citations outside Appendix A, theorem numbers unverified, polar decomposition possibly only a homeomorphism): applied in the text. The five unverified theorem numbers (Folland 2.49, Knapp 1.143, Helgason II.3.2, Knapp 5.110, 5.113) are replaced by chapter or section references with the name of the theorem; in L2(c) the polar decomposition is now quoted as a homeomorphism and the smoothness of the inverse is proved by the explicit formula g -> (g (g^* g)^{-1/2}, (1/2) log(g^* g)). Appendix A entries are proposed in the closure report.
- "P6.S8.R03 (next unit) uses this proposition's (v) and Theta_lambda": no action in this file.

## EDITORIAL, 2 DEC 2026

Job ED6_c.

Appendix A citations:
- res:A.6.13: (b) in res:P6.S8.R02.L1 (i) (existence and uniqueness of the quotient measure on G_gamma\G_varsigma, both groups unimodular; Folland reference dropped) and in the proof of res:P6.S8.R02.L9 (a) (uniqueness of Weil's measure); (a) in the proof of res:P6.S8.R02.L2 (d) (orbit homeomorphism; Helgason reference dropped; "sigma-compact" replaced by "second countable", the hypothesis of the entry).
- res:A.6.12 (b) in the proof of res:P6.S8.R02.L2 (c) (trivial modular function from the Ad-invariant non-degenerate form).
- res:A.6.15 (a) in the proof of res:P6.S8.R02.L2 (c) (polar decomposition; Knapp reference dropped).
- res:A.1.8 in the proof of res:P6.S8.R02.L10 (density of polynomial functions on K_varsigma).
- res:A.6.19: (a) in the statement of res:P6.S8.R02.L10 (existence/uniqueness of tau_Lambda; a citation in a parenthesis, the statement itself unchanged), in the proof of res:P6.S8.R02.L18 and twice in the proof of res:P6.S8.R02.L11; (c) in the proof of res:P6.S8.R02.L10 (c) (Weyl's character formula with rho_K; Knapp reference dropped).
- res:A.6.20 (a) (s = 2) in the proofs of res:P6.S8.R02.L13 (a) and res:P6.S8.R02.L14 (c).
Not cited: the existence of W_1 in the proof of res:P6.S8.R02.L14 (c) (highest weight nu with only integral differences; A.6.19 (b) is for integral weights of GL_N(C), A.6.20 has no existence clause).

Request from P6_S3 (pass 2) (L16 cited from P6_S3): informational, no change needed.
No numbered statement changed. Build P6_S8_b_ed2: 0 undefined control sequences, 0 multiply defined labels.
