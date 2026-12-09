# Referee 4 report: P6_S6_c (independent referee, 9 Dec 2026)

Results checked: res:P6.S6.R19.D1, res:P6.S6.R19.rem (added since 2 Dec); res:P6.S6.R19.L6, res:P6.S6.R19.L7, res:P6.S6.R19.L8, res:P6.S6.R19.L9, res:P6.S6.R19.L5 (fourth pass, 9 Dec). Lean read in this run with `rhq.py sig/src` (list per finding in `sections/P6_S6_c.evidence.md`, section "REFEREE 4"). All names in the `\Lean` and `\LeanRef` of the checked results exist (`build/scratch_referee4_P6_S6_c/check_refs.py`).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S6.R19.D1 | GlobalTheory.Asc.BesL (with JacL, Gen, Gen.Is, per, perAll, StBF, StFB, flatS, flBF, flFB, handP, Lnk, Lnk.κ, Gen.lhs/ker/tot/totMeas) | EXACT | nothing: BesL, JacL are BesLev, JacLev without `cpt`; P_J = fjSrc (thetaJS = e(c_S)(omega_z(h,1)Phi_0)(p_S)); handP = contractT at 0 = the printed double integral; kappa_tau = ofAdj = -xi_0^{-1} G_S^{-1}(tau w)^* G_L; (U1)-(U7) are the seven fields of Gen.Is; L, k, T, mu_a are lhs, ker, tot, totMeas | none |
| res:P6.S6.R19.rem | (remark, no Lean line) | EXACT | its claims agree with Asc.vanBF and res:P6.S9.R06.L20 | none |
| res:P6.S6.R19.L6 | GlobalTheory.T.le_adelicVectorSizeProduct_mul_unitaryQuotientHeight_pow | EXACT (correctly proved stronger form: N = 1, c_0 = (2(s+1)^{[E^+:Q]})^{-1}, as in SeenSize.le_vsize_mul_quotHeight; (a), (b) are its two inputs rat_size, vsize_rat_le) | sz matches vsize incl. the finprod convention; ||.|| and N_tau, N_v match Grow.height, normInf (operator norm), normFin | none |
| res:P6.S6.R19.L7 | GlobalTheory.T.unitaryQuotientHeight_le_of_no_short_vector | EXACT | nothing (C in R, b in N, 0 < t <= 1, hypothesis for all xi != 0) | none |
| res:P6.S6.R19.L8 | GlobalTheory.T.unitaryQuotientHeight_orthogonalSum_comparable | EXACT | nothing (both inequalities, one C and one exponent) | none |
| res:P6.S6.R19.L9 | GlobalTheory.T.unitaryQuotientHeight_comparable_wittDecomposition | EXACT | nothing (for all n in flagN d and all h, both inequalities) | none |
| res:P6.S6.R19.L5 | GlobalTheory.T.thetaLift_unfolding_integrated_over_family | EXACT | (a) is the root (B a fundamental domain for GQ W meet Rgrp W x_0; (iii) parenthesis follows from (iv) with S = all); (b), (c) agree with VanBessel.gen/gen_is/gen_lhs/gen_ker, VanJac.gen/thJ/gen_lhs, T.besselMean_period_converges_continuous, T.besselPeriod_handedFunction_converges_continuous and the assembly in Asc.vanBF, VanJac.vanFB; statement unchanged today | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S6.R19.D1 | SOUND | - | definition, no proof | - |
| res:P6.S6.R19.rem | SOUND | - | remark, no proof | - |
| res:P6.S6.R19.L6 | SOUND | - | (a) norm N_{E/E^+}(xi_i) and product formula res:A.4.19 (a) (Lean: rat_size via T.finitePlace_relativeNorm_le_localSize_pow, NumberField.prod_abs_eq_one); (b) entry <= operator norm and ultrametric bounds (vInf_mulVec_le, vFin_mulVec_le); (c) as SeenSize.le_vsize_mul_quotHeight. Recomputed. | - |
| res:P6.S6.R19.L7 | OPEN | major | The proof is a citation without a precise statement: Mahler (1946) gives the compactness criterion for lattices, Borel (1969) reduction theory, res:A.6.3 (a) Siegel sets; none states the polynomial dependence ht_S(g) <= C lambda^{-beta} for the adelic unitary group with these sizes and heights, and no Appendix A entry states it (res:A.6.3, res:P4.S1.R05 checked). The fourth-pass report itself calls this form "not verified in the primary texts" and filed an Appendix A request. The essential step is behind `GlobalTheory.htMin_of_reduced` (dom 120; rests on `T.existsReducedBasisBoundedType_of_instance`, dom 62, and `T.integralVectorBases_bounded_finite_unitaryClasses`, dom 14) and `CuspGeo.nearInst` (dom 25), via `HtMahler.quotHeight_le_of_no_short` (dom 15); about 160 declarations. Not a routine verification. | Not repairable in this run (needs either a written proof of the quantitative criterion, i.e. Minkowski reduction plus finiteness of unitary classes, or an Appendix A entry). One sentence appended to the proof saying what is not proved; Ledger remark restored after the proof (label res:P6.S6.R19.L5.ledger). |
| res:P6.S6.R19.L8 | SOUND | - | Follows HtOrth.of_sizes step by step: K_0 = max(C_3, c_0, 1), lambda = c_0/(K_0 H^N) in (0,1], lower bound C_M (K_0/c_0)^{beta_M} H^{N beta_M}; upper bound 2 C_2 ht with exponent 1 (EmbHeight.height_emb_le gives a = 1). Uses L7 as a numbered result. | - |
| res:P6.S6.R19.L9 | SOUND | - | Step 1 = HtWittLow.exists_rat_minor + minor_unip + MixPer.exists_blocks (L Y = 1 checked from e'^*G_S e = 1, e'^*G_S i_0 = 0, p_0 e = 0, p_0 i_0 = 1; det U = 1); Step 2 = exists_vsize_minor_le (Lean allows any unit z of A_E; the rational case printed is a special case; Leibniz bound recomputed); Step 3 = exists_le_vsize + quotHeight_le_pow (valid for every varpi; the remark on quotHeight_le_of_height_le is accurate); Step 4 = HtWitt.reduce + main with res:P4.S3.R13c (a), (b). Uses L7 as a numbered result. | - |
| res:P6.S6.R19.L5 | SOUND | - | The two sentences changed today now cite res:P6.S6.R19.L9 (for h_W in (b)) and res:P6.S6.R19.L8, res:P6.S6.R19.L9 (at o(h_1,1) in (c), iota_B(h_1) = iota_h(o(h_1,1))); this is what VanBessel/VanJac and vanBF/vanFB use (T.unitaryQuotientHeight_comparable_wittDecomposition, T.unitaryQuotientHeight_orthogonalSum_comparable). Exponents (a_1+1)b and (a_1a_2+1)a rechecked. Step 1 of (a) checked against QuotUnfBound.unfolded_integral_le_quotHeight. Rests on L7 through L8, L9 (recorded in the Ledger). | - |

## LEDGER REMARKS

- Before this run: none in the file (the fourth pass deleted res:P6.S6.R19.L5.ledger).
- The deleted remark listed (1) comparability along a hyperbolic decomposition and (2) along an orthogonal decomposition, and named Mahler's no-short-vector bound as their input. (1) and (2) are now proved on the page (res:P6.S6.R19.L9, res:P6.S6.R19.L8) except for that input, which was turned into the cited lemma res:P6.S6.R19.L7 without a precise reference. That item is therefore still not on the page.
- Restored: one remark titled "Ledger", directly after the proof of res:P6.S6.R19.L7, under its former label res:P6.S6.R19.L5.ledger (kept so that label_index.tsv and the citation in P16_S13_b.tex line 74 stay valid). It states the open item (the quantitative Mahler bound, polynomial in lambda), where it is used (lower bounds of L8, L9, hence L5 (b), (c)), the Lean entry points with sizes (T.unitaryQuotientHeight_le_of_no_short_vector 16, HtMahler.quotHeight_le_of_no_short, CuspGeo.nearInst 25, HtMahler.exists_vsize_le 6, htMin_of_reduced 120 with T.existsReducedBasisBoundedType_of_instance 62 and T.integralVectorBases_bounded_finite_unitaryClasses 14; about 160 in all), and how it is closed.
- Inherited items: none (the only results of other files used are res:P4.S3.R13c, whose remark res:P4.S3.R13c.ledger is titled "On the proof of ..." and lists nothing open; res:A.4.19; res:A.6.3).
- Ledger remarks after this run: 1 (res:P6.S6.R19.L5.ledger).

## CHANGED BY THE REFEREE

(no printed statement changed and no result added; one Ledger remark restored: res:P6.S6.R19.L5.ledger)

## REQUESTS TO OTHER FILES

- Appendix A editor (P15_S6.tex): the fourth pass's request (closure report "APPENDIX A REQUESTS", quantitative Mahler criterion for adelic unitary groups) stands. An entry stating res:P6.S6.R19.L7 with a precise primary reference would close res:P6.S6.R19.L5.ledger: then replace the last sentence of the proof of res:P6.S6.R19.L7 by a citation of that entry and delete the Ledger.
- P16_S13_b.tex, row of res:P6.S6.R19 (about line 74): the reference "(helper ledger at \cref{res:P6.S6.R19.L5.ledger})" is valid again (label restored); the fourth pass's request to change it is withdrawn. It may optionally read "(quotient-height comparisons at \cref{res:P6.S6.R19.L8,res:P6.S6.R19.L9}; helper ledger at \cref{res:P6.S6.R19.L5.ledger})".
- label_index.tsv (regenerated by the editors): keep res:P6.S6.R19.L5.ledger (remark, Ledger; it now sits after res:P6.S6.R19.L7); add res:P6.S6.R19.L6 (lemma, Adelic sizes of rational vectors), res:P6.S6.R19.L7 (lemma, Mahler's bound for unitary quotient heights), res:P6.S6.R19.L8 (lemma, Quotient heights along an orthogonal decomposition), res:P6.S6.R19.L9 (lemma, Quotient heights along a hyperbolic decomposition).

Build: `P6_S6_c_ref4` OK, 68 pages, 0 undefined control sequences, 0 multiply defined labels, 22 distinct undefined references (all in label_index.tsv), no overfull box in the added lines; ASCII, LF line ends.
