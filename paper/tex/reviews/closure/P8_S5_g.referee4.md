# Referee 4 report: P8_S5_g (unit P8.S5.R18, "Loop rows"), 9 Dec 2026

Independent referee. The Lean archive is the reference. Evidence, with the declarations read and the Lean pasted from the lookup tools: section `REFEREE 4` of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.evidence.md`.

Build `P8_S5_g_ref4`: OK, 70 pages.
- 0 undefined control sequences; 0 multiply defined labels.
- 0 non-ASCII bytes; CRLF kept.
- Every `\cref` target is in the file or in the label index.
- 573 Lean names, all present in the declaration index.

## STATEMENT AUDIT

Verdicts are before repair. 22 statements were audited (R18 was listed for its proof only).

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P8.S5.R18.L14 | `ReciprocityTheory.ChartRestriction.DS.DecInf.decSm` | EXACT | `thrStar`, the word-length bound `m * (2 * r + k)`, `gN`; second part = `DecS.decay`/`decay_infinite_range` (`aOf r h`, `120 N^3 ≤ h`) | none |
| res:P8.S5.R18.L15 | `GlobalTheory.T.rows_raw_mass_and_genus_mass` | EXACT | = `stLem3L0` | none |
| res:P8.S5.R18.L16 | `GlobalTheory.CritLevelGap.along_family` | DEVIATION | content exact (`DsigHC`, `40 ≤ sCl`, `RanksF`, `Conclusion3Family`; conclusions `stWeyl`, `admF6`, `admF7`, `admF8`, `PlaneWaveIsometry`, `FormAt`); "ranks property with constants $(C_0;\mathbf g)$" used before it is explained (explained only in L6, later) | parenthesis added, as in L6 |
| res:P8.S5.R18.L17 | `GlobalTheory.GramHeight.height_bounds` | EXACT | `C = 2N+7` with `N = ⌈|CT|+|Cg|+1⌉₊`; = `stHH` | none |
| res:P8.S5.R18.L18 | `Formalism.MainNotions.LatticeGluingRadicals.lattice_lemma_one` | EXACT | = `stLem1At`/`Lem1`, `stLem2At`/`Lem2` (`FixedHyp`, `PrimeHyp`, `IsTerm`), plus `radical_positive_definite` | none |
| res:P8.S5.R18.L19 | `...LatticeGluingRadicals.theorem_A_section` | EXACT | = `stThmAAt`/`ThmA` (`2 ≤ s0`, `BNondeg` = radicals equal $\Theta,\Theta''$) | none |
| res:P8.S5.R18.L20 | `...LatticeGluingRadicals.theorem_B_section` | EXACT | = `stThmBAt`/`ThmB`; (b) = `rowsT_small`. $\nu_\tau$ = `nuV` through the Gram identity `LoopTie.gram`; `X.fl t = X.fl t'` comes from the loop tie | none |
| res:P8.S5.R18.L21 | `beta_l_unique` | EXACT | = `PI.BetaLUniq`; `g ≥ 3` from `D.host.g_prime` | none |
| res:P8.S5.R18.L22 | `GlobalTheory.Sloc.CoefWeighted.coefWeightedLoc_uncond` | EXACT | = `CoefWeightedLoc` (`eps48`, `lam48`, `GapBig` with `rk48 = 2r+k+1`, `IsLowUnit`) | none |
| res:P8.S5.R18.L23 | `GlobalTheory.RMeasAll.rMeasEx_all` | DEVIATION | hypothesis printed as "well-posed (in particular ...)"; Lean `∀ τ, GoodW D τ u u' 1 (locW C u u' τ)`; conclusion = `RMeas`/`IsRootMeasR` (exact) | hypothesis now "good local choice datum for $(\tau,u,u',1)$", with reference |
| res:P8.S5.R18.L24 | `Formalism.L2.SG.LoopsTies.tiesR` | EXACT | `YFOK` (finite term sets, $W_u$-decay); conclusion `rows_TiesF` ∧ term injectivity; (b) = `BGW`, `MGW` | none |
| res:P8.S5.R18.L7 | `GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow` | EXACT | `WittDat`, `TieHyp`, `AmpDat`, `PvalForm`, `1 ≤ Cl`, `Hyp`; `volRC` = 1 without a pinned lift or datum | none |
| res:P8.S5.R18.L25 | `GlobalTheory.LoopC.FrameDet.main` | EXACT | `NG = latDet UU`; `G0 = NG / NE g ^ (r+1)` gives the "hence" | none |
| res:P8.S5.R18.L26 | `GlobalTheory.T.count_terms_gramClass_over_sublattice` | EXACT | `FrSet`, `seen` = $(\cdot)^\flat$, `L0X` = $L_\Lambda$, `HHZ` = $\mathcal H_C$; bound `NT^(2r) De^r 9^(sf) Hh^(9s+9sr+16r^2)` | none |
| res:P8.S5.R18.L27 | `GlobalTheory.T.encard_sublattices_bounded_det_le_sum` | EXACT | exponent `k + lg2f f + 1` = $k+\log_2(2f)+1$; `IsPosDef` and `finrank = k` are facts of $(W_0,h_0)$ | none |
| res:P8.S5.R18.L28 | `GlobalTheory.T.rowLattices_mean_eq_genus_mean` (+ two roots) | EXACT | (a) `IsRowReps`, `IsClassReps`, invariant $N$; (b) `congruence_at_split_frobenius_holds`, `Hb`, `XiS`, $C_\natural$ = `max 16 (1/c₀)`; (c) `stMassRatio` → `PrimitiveMeanCorankOne`, `classWeightAlt` = $\varpi_E$ | none |
| res:P8.S5.R18.L29 | `GlobalTheory.LoopC.PairMean.main` | EXACT | hypotheses `stLem3L0` (= L15) and `congruence_at_split_frobenius_holds … C₁`; `MeanFlagPairCount` with `A_d`, `cntPairs` | none |
| res:P8.S5.R18.L30 | `GlobalTheory.LoopC.Partner.partners_le` | EXACT | = `PartnerCountBound` | none |
| res:P8.S5.R18.L31 | `GlobalTheory.LoopC.GenericMean.main` | EXACT | hypothesis = (c) of L28; `stSW` with `∏ τ, nV` = $n_{\rm tot}$ | none |
| res:P8.S5.R18.L32 | `GlobalTheory.T.rowCounts_uniform_constants_families` | EXACT (proved stronger form) | Lean `OwnEv` (eventually); printed "at every point with $x\ge0$"; the Lean proof takes `x0 = 0` and `thr = 1`; `adm20`/`stHH`/`stSW`/`adm21` unfolded | none |
| res:P8.S5.R18.L33 | `GlobalTheory.DegStepG.degI_along_family` | DEVIATION | content exact (`DegreeRatioUnitShiftBound`, `HypTT`, `normWin`, `GoodW`, `GoodS`, `l1dist`, `epsI`, `D.R.r = k+m-1 = 2r_S+k+1 = N`; `C = 1`, `θ_5 = 1000`); "ranks property with constants" not yet explained at that point | parenthesis added, as in L6 |
| res:P8.S5.R18.L6 | `GlobalTheory.T.loopRowBounds_along_family_largeGaps` | DEVIATION | the row ties and term injectivity of (b) were glosses; the third ("entries ... lie in the lattice") did not say what was meant. Lean: `rows_TiesF` = `TermPtsTie ∧ LatticeDeterminantFactorization ∧ wordPairEntriesInLattice`; `wordPairTermInjective` uses `TEqv` (frame equivalence over $(\Lambda,F^0)$) | the three ties and term injectivity written out field by field |

Totals:
- 18 EXACT, of which one (L32) is a proved stronger form;
- 4 DEVIATION (L6, L16, L23, L33);
- 0 WRONG;
- 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue, with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P8.S5.R18.L14 | SOUND | — | tensor induction with Zuckerman (A.6.26) and Schur (A.6.24(c)); `room` gives `thrStar ε + (h/8+1) < h` | — |
| res:P8.S5.R18.L15 | SOUND | — | unique unimodular overlattice; one genus (A.4.40(c)); fibre count $((T^k-1)/(T-1))^f$; gluing $(T-1)^f$ | — |
| res:P8.S5.R18.L16 | SOUND | — | (i) Weyl, A.6.7(c); (iv) ranks property × L15(i) × (i); (ii) with P14.S4.W20.L2; (iii) via `sz_tcritLower` | — |
| res:P8.S5.R18.L17 | SOUND | — | Cauchy–Binet reduction, product formula, constant `2N+7` | — |
| res:P8.S5.R18.L18 | SOUND | — | gluing, index scaling, splitting coordinates | — |
| res:P8.S5.R18.L19 | SOUND | — | Hadamard–integrality bound; determinant split; rank-one radical factors | — |
| res:P8.S5.R18.L20 | SOUND | — | $2\times2$ transition matrix, congruences at $T,T'$, norm argument | — |
| res:P8.S5.R18.L21 | SOUND | — | eigenvalue $\mu$ with $\mu\bar\mu=1$, $\mu\in\cO_E$, $(\mu-1)/g\in\cO_E$, $g\ge4$ | — |
| res:P8.S5.R18.L22 | SOUND | — | Cartan decay (A.6.8) and volume growth (A.6.15) | — |
| res:P8.S5.R18.L23 | SOUND | — | cell representative; root Haar measure; Weil quotient (A.6.13(b)) | — |
| res:P8.S5.R18.L24 | SOUND | — | construction with the named tie lemmas (`tiesAt`, `frameChangeC_holds`, `BGW`, `MGW`) | — |
| res:P8.S5.R18.L7 | SOUND | — | via L12 and L13; same-cell height | — |
| res:P8.S5.R18 | SOUND (relies on L6) | — | Steps 1–5 match `loopRowS_of_sub`, `loop_rows_closed_gap`, `loopRowS_of_raised`; the open item of L6 is in the Ledger | — |
| res:P8.S5.R18.L25 | SOUND | — | pseudo-basis discriminant `latDetH_pseudo`; `det_gram` = $(-1)^{r_S+1}G$; `exists_norm_eq` $T\,h(w,w)=G$ gives $\tau(G)\ge0$; the $\rd_E$ powers check | — |
| res:P8.S5.R18.L26 | SOUND | — | seven steps against `TermsOver.main`, `FrCount.main`, `FrameMove.exists_exact_frame`, `Lifts.main`, `FrEx.cntCl_ExSet_le`, `FixedLift.card_frames_le` (dom 120, written out in (a)–(f)), `GramSize.main` (`C₀ = 2*|CT|+3`, `Z₁ = Z`). Checked: the packing count of A.3.6(b)(i) with $\nu=N(I)^{-1}$; `xClasses`; `exists_reps_cofVec_orth_mod_rowSpace`; the exponents $D_e^2N^2Q\le H_h^9$ and $Q^{2r_S^2}\le H_h^{16r_S^2}$ | — |
| res:P8.S5.R18.L27 | SOUND | minor | the count of submodules of index $\le X$ is a pointer (`SubCount.index_le` → `ideal_count_statement` → `submoduleIndexCountO`, dom 20); it is a classical count and acceptable | — |
| res:P8.S5.R18.L28 | SOUND | — | (F1)–(F4) with A.4.38, A.4.3, A.4.40, P8.S6.R05.L16 and A.3.6(b)(i). Exponents checked: middle coranks, $9s+13\le16s$ and $4\log_2f\le16\log f$; corank one, $H^{10+3l}\le H^{11+3l}$ | — |
| res:P8.S5.R18.L29 | SOUND | minor | the constant matches `PairMean.main`; common sublattice via `LatticeSpanEquality`; $K\le9^{sf}(\tilde H^8)^{\dots}$; summation over $d$. The descent for uniqueness of $\beta$ is terse but complete (descent gives nilpotent $\gamma-1$, and an isometry of a definite space is semisimple) | — |
| res:P8.S5.R18.L30 | SOUND | — | constant `max(C₀,37,CT)`; $\Theta=H'$; partner lift integrality; $9+12r_S+16r_S^2\le37r_S^2$ | — |
| res:P8.S5.R18.L31 | SOUND | — | constant `max(C1,CT,C3,60)`; $\det\mathfrak S\le G$; `exponent_sum_le` needs `Real.log f ≤ Real.sqrt r`, which the standing hypotheses give | — |
| res:P8.S5.R18.L32 | SOUND | — | literally the Lean proof (`uniform_counts`) | — |
| res:P8.S5.R18.L33 | SOUND | — | gap near the parameter, Harish-Chandra ratio (A.6.1(e) via (G4)), Vandermonde telescoping in $[N^{-1},N]$; the formal proof discards the mass-ratio and pointwise-bound hypotheses (`intro _ hH _`) | — |
| res:P8.S5.R18.L6 | OPEN | minor (exposition) | Step 0, the uniform amplitude bounds, is not on the page: `GlobalTheory.T.amplitude_bounds_uniform_large_gap_families` (dom 53, cone 25,380), recorded in the Ledger. Exposition faults: `pc` and $\delta_m$ undefined; "$C_2\ge0$" not given by the Lean (`∃ C C2 Ch thr : ℝ, 0 ≤ C ∧ 0 ≤ Ch ∧`). The other steps use L11, L17, L19, L20, L29–L31 and small arithmetic pointers | defined $\mathrm{pc}(c,s)=c(s+m)m+c\,c_F$ (`pairCountExponent`) and $\delta_m\in[0,\frac14]$; corrected the claim on $C_2$ |

Totals:
- 23 proofs reviewed: 22 SOUND, 1 OPEN (L6, with the Ledger).
- 0 blockers, 0 majors, 4 minors; 0 outlines found.
- 0 proofs repaired; the minor exposition faults were fixed.

## LEDGER REMARKS

`res:P8.S5.R18.ledger` remains, with one open item: the uniform amplitude bounds of Step 0 of L6.
- Entry point: `GlobalTheory.T.amplitude_bounds_uniform_large_gap_families` (dom 53, transitive cone 25,380 counting itself).
- Six unwritten links: `T.uniform_amplitude_bound_wide_range_large_gap` (8 / 15,593), `FamDlGap.ptDl_along_family_gap` (6 / 14,964), `AmpFamGap.amplitudeNormDegree_along_family_largeGaps` (3 / 7,716), `GapUAmp.abs_all_along_family_gap` (3 / 5,464), `GapAmp.schur_along_family` (3 / 5,713) and `ampBounds_uniform_of_inputs` (14 / 1,255).
- I recomputed all these sizes. The remark's figures are one less in each cone (the entry point itself is not counted there); they are correct.

Item (1) of the earlier remark (the uniform counting constants) was removed by the fourth closing editor. It is now in fact on the page: L25–L32, checked above. Nothing was restored.

Amended:
- the chain has a third on-page input, `GapAmpUniform.weyl_fam_gap` = L16 (i); added;
- one sentence added for the inherited dependence: the theorem takes `res:P8.S4.R31` as an input, and that result's open item `rem:P8.S4.R31.ledger` (entry `GlobalTheory.HatNF.basicLiftAll_zero`, dom 228) lies in the cone of `GlobalTheory.discreteSeriesCoef_pointwiseBound`, which discharges `BpJoin.ThmBpDS`. That upstream item is still open.

Inherited items resolved: none. The remark cited no other file's Ledger before this pass.

## CHANGED BY THE REFEREE

res:P8.S5.R18.L6
res:P8.S5.R18.L16
res:P8.S5.R18.L23
res:P8.S5.R18.L33

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: add `res:P8.S5.R18.L25` to `res:P8.S5.R18.L33` (lemmas, file `P8_S5_g`), as the fourth closing editor already asked. Their `\cref`s resolve within this file.
- `paper/tex/sections/P16_S15.tex`, table of open items, row `res:P8.S5.R18.ledger`: the remark now also cites `rem:P8.S4.R31.ledger` (inherited) and names `weyl_fam_gap` as an on-page input.
