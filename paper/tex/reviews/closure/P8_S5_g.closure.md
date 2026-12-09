# Closure report (Pass 4, 9 Dec 2026): P8_S5_g (unit P8.S5.R18, "Loop rows", with D1, L1-L33 and R18)

This report replaces the Pass 3 report. The Pass 3 version is kept in `reviews/closure_pass3/P8_S5_g.closure.md`.

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.tex` (CRLF, ASCII). Evidence: section `CLOSURE (fourth pass, 9 Dec 2026)` of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.evidence.md`.

Build `P8_S5_g_close4`:
- OK, 69 pages. The build after Referee 3 (`P8_S5_g_g`) had 53, so +16 pages.
- 0 undefined control sequences, 0 multiply defined labels, 0 missing characters in the log.
- 0 non-ASCII bytes.
- 0 `\cref` targets that are missing from both the file and the label index.
- 563 unique Lean names, all present in the declaration index.

Preservation:
- All 37 earlier labels are kept, in their original order.
- The 26 earlier `\Origin` marks and 26 earlier `\Lean` lines are kept unchanged.
- No statement of an earlier result changed (checked by script).
- 9 lemmas were added, each with its own `\Origin` and `\Lean` line.

Ledger remarks: 1 before, 1 after (`res:P8.S5.R18.ledger`, narrowed from two items to one).

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P8.S5.R18.ledger | (1) uniform counting constants: umbrella `GlobalTheory.T.rowCounts_uniform_constants_families` (cone 5,250) | (4) real argument written | New Lemma `res:P8.S5.R18.L32`. It is stated at every point with $x\ge0$, which is stronger than the Lean "eventually"; the formal proof takes $x_0=0$. Steps 0, 2 (iii) and 4 of `res:P8.S5.R18.L6` now cite it. Item dropped. |
| res:P8.S5.R18.ledger | (1a) `GlobalTheory.T.count_terms_gramClass_over_sublattice` (dom 264) | (4) real argument written; uses (2) `res:A.3.6`(b)(i) | New Lemma `res:P8.S5.R18.L26` (frame classes of term flags over a sublattice), proved in seven steps: row-lattice split, exact Gram frame, lifts, fixed lift (packing count, row-space classes, skew solutions, Eichler moves, central element), Gram size, assembly. Supporting new Lemmas: `res:P8.S5.R18.L25` (frame determinant of a term) and `res:P8.S5.R18.L27` (sublattices of bounded determinant). |
| res:P8.S5.R18.ledger | (1b) `GlobalTheory.T.mean_count_primitive_sublattices_over_genus` and `GlobalTheory.T.mean_primitive_corank_one_sublattices_bound` | (4) real argument written; uses (1) `res:P8.S6.R05.L16`, `res:P5.S3.R08` | New Lemma `res:P8.S5.R18.L28`: (a) row mean equals genus mean; (b) middle and top coranks; (c) corank one under Siegel's mass ratio. |
| res:P8.S5.R18.ledger | (1c) `GlobalTheory.LoopC.PairMean.main` (dom 94) | (4) real argument written | New Lemma `res:P8.S5.R18.L29` (mean flag-pair count). Ingredients: common sublattice, uniqueness of $\beta$ by congruence descent, the counts of `L26`/`L27`, and the mean of `L28`(a). |
| res:P8.S5.R18.ledger | (1d) `GlobalTheory.LoopC.Partner.partners_le` (dom 6) | (4) real argument written | New Lemma `res:P8.S5.R18.L30` (partner count). The integrality of the partner lift is written out. |
| res:P8.S5.R18.ledger | (1e) `GlobalTheory.LoopC.GenericMean.main` (dom 29) | (4) real argument written; uses `res:P8.S5.R18.L18`(a) | New Lemma `res:P8.S5.R18.L31` (switch bound). |
| res:P8.S5.R18.ledger | (2) uniform amplitude bounds: umbrella `GlobalTheory.T.amplitude_bounds_uniform_large_gap_families` (dom 53, cone 25,379) | (5) narrowed, still open | Kept as the single Ledger item, now naming its six unwritten links with dominated subtrees and cones. |
| res:P8.S5.R18.ledger | (2a) link `GlobalTheory.CritLevelGap.tcritLow_along_family_gap` | (1) already written in this file | This is `res:P8.S5.R18.L16`(iii) ($k^{3r_S}\le g^{-m}T_{\rm crit}(w,\tau)$ under SH, for $C_{l,\Fam}\ge40$). The Ledger points there. |
| res:P8.S5.R18.ledger | (2b) link `GlobalTheory.DegStepG.degI_along_family` (dom 7, cone 1,254) | (4) real argument written; uses (2) `res:A.6.1`(e) via (G4) | New Lemma `res:P8.S5.R18.L33` (unit shifts of formal degrees along families). Proof: gap near the parameter; Harish-Chandra ratio; Vandermonde telescoping. The Ledger points there. |
| res:P8.S5.R18.ledger | (2c)-(2h) links `T.uniform_amplitude_bound_wide_range_large_gap` (dom 8, cone 15,592), `FamDlGap.ptDl_along_family_gap` (dom 6, cone 14,963), `AmpFamGap.amplitudeNormDegree_along_family_largeGaps` (dom 3, cone 7,715), `GapUAmp.abs_all_along_family_gap` (dom 3, cone 5,463), `GapAmp.schur_along_family` (dom 3, cone 5,712), `ampBounds_uniform_of_inputs` (dom 14, cone 1,254) | (5) still open | Not reconstructed. Their large shared engines (`amplitude_eq_kFiniteOrbitalIntegral_gap`, `majorantLength_moments_amplitudes_largeGap`, `Amp.AbsRange.abs_range`, `Amp.schurSt_of_big_tie`, `amplitudeMultOneDecay_of_largeGapHypotheses`, `bessel_schur_gap`) are on the page in no section file. |

The statement of the newly written amplitude link, pasted from the index:

```
theorem degI_along_family : Formalism.HermitianLatticesTheory.SiegelMassRatio → GlobalTheory.GapIn.Hyp → BpJoin.ThmBpDS →
    ∀ Cg cb Cu cT CT C0 C1 : ℝ, ∃ C thr : ℝ, 0 ≤ C ∧ ∀ (eps : ℝ) (Fm : FamP eps), thr ≤ sC' Fm → thr ≤ sCl Fm →
      PX.RanksF Fm C0 Cg cb Cu cT CT → ∀ Cn : ℝ,
        OwnEv Fm fun C' Cl x i => Formalism.MainNotions.BridgeLemma.DegreeRatioUnitShiftBound (Fm.D x i) (Fm.L x i) C' Cl Cg cb Cu cT CT C0 Cn C1 C := by
```

## CHANGED OR ADDED RESULTS

Unnumbered paragraph added: "Frame classes and the four counts", placed before `res:P8.S5.R18.L25`. It is notation only; no statement.

| label | status | content | Lean root |
|---|---|---|---|
| `res:P8.S5.R18.L25` | added | frame determinant of a term: $N_G=\det(\mathrm{UU})=\prod_\tau G_\tau(\hat Z)$ | `GlobalTheory.LoopC.FrameDet.main` |
| `res:P8.S5.R18.L26` | added | frame classes of term flags over a sublattice | `GlobalTheory.T.count_terms_gramClass_over_sublattice` |
| `res:P8.S5.R18.L27` | added | sublattices of bounded determinant | `GlobalTheory.LoopC.SubCount.main` |
| `res:P8.S5.R18.L28` | added | genus means of primitive sublattices, parts (a)-(c) | `GlobalTheory.T.mean_count_primitive_sublattices_over_genus`, `GlobalTheory.T.mean_primitive_corank_one_sublattices_bound`, `GlobalTheory.T.rowLattices_mean_eq_genus_mean` |
| `res:P8.S5.R18.L29` | added | mean flag-pair count | `GlobalTheory.LoopC.PairMean.main` |
| `res:P8.S5.R18.L30` | added | partner count | `GlobalTheory.LoopC.Partner.partners_le` |
| `res:P8.S5.R18.L31` | added | switch bound (mean count of generic term flags) | `GlobalTheory.LoopC.GenericMean.main` |
| `res:P8.S5.R18.L32` | added | uniform counting constants along families; stronger form, at every point with $x\ge0$ | `GlobalTheory.T.rowCounts_uniform_constants_families` |
| `res:P8.S5.R18.L33` | added | unit shifts of formal degrees along families, exact form with $C=1$, $\theta_5=1000$ | `GlobalTheory.DegStepG.degI_along_family` |
| `res:P8.S5.R18.L6` | changed, proof only | Opening sentence; Step 0 (counting statement now `L32` with `L29`-`L31`, `L17`); Step 2 (i), (iii); Step 3 (i); Step 4 (`L32`(iii),(iv) = `L31`, `L30`). References to "Ledger item (1)/(2)" were replaced. The statement is unchanged. | — |
| `res:P8.S5.R18.ledger` | changed | Now lists `L25`-`L33` among the results that follow the formalized proofs. One item is left (uniform amplitude bounds), with its six unwritten links and their cones. Two inputs of the chain point to `L16`(iii) and `L33`. Source length is 3,131 characters (was 3,801 at the start of this pass). | — |

## STILL OPEN

- `res:P8.S5.R18.ledger`: the uniform amplitude bounds of Step 0 of `res:P8.S5.R18.L6`. Entry point `GlobalTheory.T.amplitude_bounds_uniform_large_gap_families` (dom 53, transitive cone 25,379). Six unwritten links:
  - `GlobalTheory.T.uniform_amplitude_bound_wide_range_large_gap` (dom 8, cone 15,592);
  - `GlobalTheory.FamDlGap.ptDl_along_family_gap` (dom 6, cone 14,963);
  - `GlobalTheory.AmpFamGap.amplitudeNormDegree_along_family_largeGaps` (dom 3, cone 7,715);
  - `GlobalTheory.GapUAmp.abs_all_along_family_gap` (dom 3, cone 5,463);
  - `GlobalTheory.GapAmp.schur_along_family` (dom 3, cone 5,712);
  - `GlobalTheory.ampBounds_uniform_of_inputs` (dom 14, cone 1,254).

## INHERITED

none. Notes on what the new lemmas rely on:
- `L25`-`L32` cite only:
  - results of this file;
  - `res:P8.S6.R05.L16` (file `P8_S6_a`, no Ledger remark);
  - `res:P5.S3.R08`;
  - Appendix A.
- `L33` carries the exact hypotheses of its Lean root:
  - Siegel's mass formula `res:P5.S3.R08`;
  - the gap input `res:P6.S6.R43d` with (G2)-(G4);
  - the pointwise bounds `res:P8.S4.R31`, whose file `P8_S4_g` has the open remark `rem:P8.S4.R31.ledger`.

  Its proof uses only the gap input. The formal proof discards the other two hypotheses (`intro _ hH _`), so nothing open is inherited.

## APPENDIX A REQUESTS

none. The new lemmas cite only existing Appendix A results:
- `res:A.3.6`(b)(i): packing count for definite lattices;
- `res:A.6.1`(e): Harish-Chandra's formal degree, via (G4) of the gap input.

The class-number bound $\mathrm{cl}_E\le\abs{d_E}^{(1+\log_2[E:\mathbb Q])/2}$ used in `L31` is proved in the formalization from Minkowski's bound and is cited there by its Lean name. If the editors prefer a classical citation, a Minkowski-type class-number bound could be added to A.3. This is optional and not needed for correctness.

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: add `res:P8.S5.R18.L25` through `res:P8.S5.R18.L33` (lemmas, `P8_S5_g`). Titles:
  - L25 "Frame determinant of a term";
  - L26 "Frame classes of term flags over a sublattice";
  - L27 "Sublattices of bounded determinant";
  - L28 "Genus means of primitive sublattices";
  - L29 "Mean flag-pair count";
  - L30 "Partner count";
  - L31 "Switch bound: mean count of generic term flags";
  - L32 "Uniform counting constants along families";
  - L33 "Unit shifts of formal degrees along families".
- `paper/tex/sections/P16_S15.tex`, table `tab:P16.S15.open`, row `res:P8.S5.R18.ledger`: the remark is shorter now (3,131 source characters by this file's measure, down from 3,801). Table `tab:P16.S15.ledger` ("Results", "Pointers" for Part VIII) gains 9 results and the delegated pointers listed in the evidence.

## EDITORS' ITEMS

none
