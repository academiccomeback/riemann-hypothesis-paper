# Closure report: P8_S5_b (unit P8.S5.R24)

Closing editor, job P8_S5_b+1, 2026-11-30. Ledger remarks before: 1 (rem:P8.S5.R24.ledger, 7 items). After: 1 (same label, 6 open items).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S5.R24.ledger | (1) coordinate covolume of a fundamental domain of N_O(w) and box volume (L1, Steps 1 and 3) | (5) still open | kept; rewritten with the structure of the Lean proof (KapLaw, NOfib, BlockCovol, product formula, frame-change determinant) and sizes |
| rem:P8.S5.R24.ledger | (2) Jacobian of the gauge (JG), its derivation from (G2), transport to L2; proofs of (G1), (G2) | (5) still open | kept; sizes added |
| rem:P8.S5.R24.ledger | (3) chart, group-side limit, tuple-side Jacobian (L3) | (5) still open | kept; sizes added |
| rem:P8.S5.R24.ledger | (4) decomposition of the orbit measure and finite volume omega_f(K_f Y) = prod_v omega_v(S)(K_v Y), local Witt, integral Witt a.e. (L5 Step 1) | (4) real argument | written as new Lemma res:P8.S5.R24.L8 (restricted product of the local fibre measures, uniqueness from factorisable test functions, integral Witt theorem a.e. by transvections); L5 Step 1 now cites it; item removed from the Ledger |
| rem:P8.S5.R24.ledger | (5) local densities of L6 (Steps 1 to 3) | (5) still open | kept; sizes added |
| rem:P8.S5.R24.ledger | (6) existence of the disintegration, diagonal elements, energy inequality (L7) | (5) still open | kept; sizes added |
| rem:P8.S5.R24.ledger | (7) normalising arithmetic, local volume ratios (V), index identity (I), row mass (part (i), Steps 4 and 5) | (5) still open | kept; sizes added |

## CHANGED OR ADDED RESULTS

- res:P8.S5.R24.L8 — added — decomposition of an orbit measure into the archimedean fibre measure and a finite-adelic measure omega_f, and the finite volume omega_f(K_f Y) = prod_v omega_v(S)(K_v Y) (first Lean roots Formalism.L2.SG.Pf.NcS.SplitSk.OmDecomp, OmFinVol; part (ii) stated without the unused Haar-measure hypothesis of OmFinVol, a correctly proved stronger form).

(No printed statement of an existing numbered result was changed. The proof of res:P8.S5.R24.L5, Step 1, now cites res:P8.S5.R24.L8.)

## STILL OPEN

- rem:P8.S5.R24.ledger (1); coordinate covolume and box volume in res:P8.S5.R24.L1 (block lattices of N_O(w), their covolumes, product formula; frame-change determinant); Formalism.L2.SG.Pf.NcReal.JX.coordCovol_of, kapLaw_holds, NOf.nofib_holds, CovB.blockCovol_holds, refNBox_of, FR.frameRow_holds; root CovolRef_outright dominates about 700 declarations (cone about 2400).
- rem:P8.S5.R24.ledger (2); Jacobian of the gauge and its transport in res:P8.S5.R24.L2, proofs of (G1), (G2); Formalism.L2.SG.Closed.JacGauge_holds (about 440 dominated, cone about 1850), jacGauge_of_rhsW, NcReal.JX.jacLocX_of, NcReal.JX.placeStep, GlobalTheory.RankOneChart.rhsWLim, GlobalTheory.GaugeVolumeUD.gaugeVolUD.
- rem:P8.S5.R24.ledger (3); chart, group-side limit, tuple-side Jacobian in res:P8.S5.R24.L3; PI.AprimeInfW.grpStd_full (121), PI.AprimeInfW.tupStd_of_sm, PI.AprimeInfAsm.aprimeInf_of_good (208); root aprime_infinite_real about 990 dominated (cone about 1800).
- rem:P8.S5.R24.ledger (5); local densities in res:P8.S5.R24.L6; Formalism.L2.SG.Pf.NcVal.OmVSt.OmVZ.omVLocU_holds, omVBadT_holdsX (166), OmVc.omVScale_holdsX; root omV_holdsX about 1000 dominated (cone about 1900).
- rem:P8.S5.R24.ledger (6); disintegration existence, diagonal elements, absolute convergence, energy inequality in res:P8.S5.R24.L7; haar_disintegration_real_holds, EnergyInst.inInfinityXAt (182), EnergyAbs.energyAbs_holds (122); root realObj_inInfinityX_jsz about 680 dominated (cone about 13000).
- rem:P8.S5.R24.ledger (7); normalising arithmetic and local inputs (V), (I), row mass in res:P8.S5.R24 (i); normalizing_arithmetic_holds (207 lines, cone about 2300), NcVal.volTypV_holds (138 dominated), AlTieIdx.indexTypC_holds, RowsMassW.row_lattice_mass (292).

## APPENDIX A REQUESTS

1. Witt's extension theorem for hermitian forms (used in res:P8.S5.R24.L8 (ii), in the proof of res:P8.S5.R06.L2 (a) and in res:P8.S5.R06.L7 (i)). Proposed entry: "Let R be a field of characteristic not 2 or a finite product of such fields, with an involution of order at most 2 whose fixed ring is a field K (in particular R = F_v (x)_F E for a quadratic extension E/F and a place v, or R = C with complex conjugation), and let (W,h) be a non-degenerate hermitian space (free R-module of finite rank). Every isometry between two submodules U, U' of W (for the restriction of h; U, U' free direct summands) extends to an isometry of W. In particular two linearly independent tuples of W with the same Gram matrix lie in one orbit of U(W)." Reference: W. Scharlau, Quadratic and Hermitian Forms, Grundlehren 270, Springer 1985, Chapter 7 (Witt's theorem for hermitian forms; the split case R = K x K reduces to linear algebra over K). The formalization proves the local form as Formalism.L2.SG.Pf.NcS.WittLocPf.local_witt_theorem.
2. Restricted product of measures (used in res:P8.S5.R24.L8 (i)). Proposed entry: "Let (W_v, m_v) be countably many sigma-finite measure spaces and L_v in W_v measurable sets with m_v(L_v) finite, such that for every finite set T of indices the product of the m_v(L_v), v not in T, converges to a finite limit. Then there is a measure rho on the product of the W_v, carried by the families with x_v in L_v for almost all v, such that the integral of prod_v f_v(x_v) equals prod_v of the integral of f_v dm_v for every family of m_v-integrable f_v with f_v the indicator of L_v for almost all v." Reference: the existence of infinite products of probability measures (Halmos, Measure Theory, the chapter on product spaces), applied to the normalised measures m_v restricted to L_v, multiplied by the convergent product of the masses, finitely many factors being added by finite products; restricted products of local measures in this sense are used in Tate's thesis (Cassels-Froehlich, Algebraic Number Theory, Chapter XV). The formalization proves it as PI.VolStabS.rpAbs_holds.

## REQUESTS TO OTHER FILES

- Appendix A (P15): add the two entries above (Witt's extension theorem for hermitian forms; restricted product of measures), so that the citations in res:P8.S5.R24.L8 can be made by label.

## EDITORS' ITEMS

- Witt's theorem for hermitian forms has no Appendix A entry (evidence, "Results used that are not in the unit's deps"): applied as an Appendix A request (above); the text cites Scharlau, Chapter 7, and the formalized local theorem.
- Macdonald's formula for vol U(j) (remark rem:P8.S5.R24.gauge, normalisation not compared): dismissed for now; (G1) is part of the open Ledger item (2), and the remark states honestly that the normalisation has not been compared.
- audit_P8_e DEVIATION of P8.S5.R24 (raw Lean field names in (i)): already corrected by the auditor; checked that the printed (i) uses n_0(b), alpha(b), v_H, v_N, v_{N'}, v_{H',a}, v_G: applied (no change needed).
