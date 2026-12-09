# Closure report: P8_S4_d (closing editor, job P8_S4_d, 2026-11-30)

Unit P8.S4.R27 (the model-place theorem and the built bounds). Ledger remarks before: 5. After: 4 (`rem:P8.S4.R27.L12.ledger` new and narrower; `rem:P8.S4.R27.L2.ledger` kept; `rem:P8.S4.R27.L4.ledger` reduced; `rem:P8.S4.R27.ledger` reduced to statement items). Removed: `rem:P8.S4.R27.L1.ledger`, `rem:P8.S4.R27.L3.ledger`. Six lemmas added before L1 (`res:P8.S4.R27.L7`-`L12`, with the notation remark `rem:P8.S4.R27.anconv`). Build `P8_S4_d_close`: OK, 33 pages (was 26), 0 undefined control sequences, 0 multiply defined labels, 41 undefined references (all to labels of other files, all present in label_index.tsv), 1 overfull box (14pt). Details and evidence levels: section CLOSURE of `sections/P8_S4_d.evidence.md`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R27.L1.ledger | (1) chart equations for the matrix coefficients of a Bessel transform | (4) | written: `res:P8.S4.R27.L11` Steps 1-3 (system, chart, principal symbols via Capelli determinants and interpolation, ellipticity) |
| rem:P8.S4.R27.L1.ledger | (2) exclusion of the nilpotent symbol on Omega, verification of the system for J_f, covering by charts | (4) | written: `res:P8.S4.R27.L10` (complete linear-algebra proof after `JfS.Sym.symbolNil_direct`) and L11 Step 1; L1 (i) now proved from L8, L9, L11 |
| rem:P8.S4.R27.L1.ledger | (3) weighted form of elliptic regularity | (2) | cited `res:A.6.11`, which is exactly the multi-order form used (same Lean declaration, up to a linear change of coordinates) |
| rem:P8.S4.R27.L1.ledger | (4) domination for differentiation under the integral sign; decay of the iterates of the cut-off | (4) | written: `res:P8.S4.R27.L7` (orbit bound by LU factorisation), `res:P8.S4.R27.L8` (majorant, differentiation, C(Y) under the integral), `res:P8.S4.R27.L9` (decay classes, budget); L1 (iv), (v) rewritten |
| rem:P8.S4.R27.L2.ledger | (1) normal-form theorem of the actual transfer matrix | (5) | kept (cone about 3700) |
| rem:P8.S4.R27.L2.ledger | (2) gauge construction (frame modifications, rotation statement) | (5) | kept (cone about 5760) |
| rem:P8.S4.R27.L2.ledger | (3) truncation of Step 4 | (5) | kept |
| rem:P8.S4.R27.L2.ledger | (4) descent and transport of the coordinate vectors | (5) | kept |
| rem:P8.S4.R27.L3.ledger | square-integrability input of (ii) | (4) | written in the proof of L3 (ii) from L9 and the new `res:P8.S4.R27.L12`(a); the analytic input L12(a) is open (moved to `rem:P8.S4.R27.L12.ledger`) |
| rem:P8.S4.R27.L3.ledger | reality of the energies (iii) | (4) | written in the proof of L3 (iii) (good functions, adjoint step, induction, commutation, hermitian symmetry of beta) from L9 and L12(b),(c); L12(b),(c) open (moved to the L12 ledger) |
| rem:P8.S4.R27.L4.ledger | (D) decay, domination by the budget | (4) | written in the proof of L4 (D) after `jDecayTrQQd_of_leaves`, given (H) and L12(a) |
| rem:P8.S4.R27.L4.ledger | operators A-hat, R_0, D, D_rb, D_r of a level named only | (1) | cited `res:P8.S4.R16.D1` |
| rem:P8.S4.R27.L4.ledger | (H) hat operators as transported differential operators | (5) | kept |
| rem:P8.S4.R27.L4.ledger | (B) bounded operators as transported multiplications | (5) | kept |
| rem:P8.S4.R27.L4.ledger | (S) adjoints, group adjointness, assembly (A) | (5) | kept |
| rem:P8.S4.R27.ledger | bordered Capelli determinants, quantum minor | (1) | cited `res:P8.S4.R21.L2`(c),(d) |
| rem:P8.S4.R27.ledger | Nrm, w_rho, site matrices of the model | (1) | cited `res:P8.S4.R16.D1` (and `res:P8.S4.R21.L2`(f)) |
| rem:P8.S4.R27.ledger | A-hat, R_0, D, D_rb, D_r | (1) | cited `res:P8.S4.R16.D1` |
| rem:P8.S4.R27.ledger | normaliser n_v, thresholds Theta^D, Theta^L, volumes | (1) | cited `res:P8.S4.R07.L1`(b),(d) in D7(c), with the identification Theta^D = szD, Theta^L = szL |
| rem:P8.S4.R27.ledger | period lattices Lambda_{b,s} | (1) | formula written in D7(c), cited `res:P8.S4.R07.L1`(d) |
| rem:P8.S4.R27.ledger | numbers b(p), Gamma_i | (3) | written out in `rem:P8.S4.R27.D4.RR` (Lean `D.bSt`, `D.GamLev`) |
| rem:P8.S4.R27.ledger | letter operators, slices, orbital vectors of the Gram kernel | (5) | kept (statement part of the remark) |
| rem:P8.S4.R27.ledger | top lift, type projectors, top kernel, class D^+ | (5) | kept (statement part of the remark) |
| rem:P8.S4.R27.ledger | (B) Step 1, form limit | (1) | part (B) is `res:P8.S4.R07.L6` (same formal statement); proof given there; recap kept |
| rem:P8.S4.R27.ledger | (B) Step 2, local statements for compactly supported data | (1) | as above |
| rem:P8.S4.R27.ledger | (B) Step 3, local-to-global combination | (1) | as above |
| rem:P8.S4.R27.ledger | (B) limit statements | (1) | as above |
| rem:P8.S4.R27.ledger | order: proof of (B) used `res:P8.S4.R30`, placed later | (1) | resolved: the proof of (B) is that of `res:P8.S4.R07.L6`, which follows R30 |

## CHANGED OR ADDED RESULTS

- rem:P8.S4.R27.anconv: added (notation for L7-L12: L_X, R_X, unit words, Lie of a closed subgroup, the integration domain S, psi(p), rho_p, the threshold condition Th(A,m), A_B = 2(k+r)(r+1)+1)
- res:P8.S4.R27.L7: added (orbit bound ||n||, ||n'|| <= C ||n^{-1}gn'||^{2r+1} on compact subsets of G cap Omega; Lean `Orb.orbit`)
- res:P8.S4.R27.L8: added (domination, differentiation under the Bessel integral, C(Y) J_F = J_{C(Y)F}; Lean `JF.JDom`, `JF.JWords`, `Gr.jf_mem_FFlM`, `JF.CVUnderInt` with `JF.CVRho`)
- res:P8.S4.R27.L9: added (cut-off in decay classes, C(Y) lowers the class by n, budget inequalities; Lean `PBE.cutF_inCC`, `En.CVInCC`, `thr_of_budget`, `En.thr_budget`, `En.weight_budget_L2_inequality`, `ER.bound_aux`)
- res:P8.S4.R27.L10: added (no non-zero nilpotent Xi orthogonal to Lie U_W(z)+Lie N and to Ad(g)(Lie U_W(z')+Lie N) at g in G cap Omega; Lean `JfS.SymbolNil` with `LieSsetSplit`)
- res:P8.S4.R27.L11: added (C^n solutions of the Bessel system with Capelli eigen-equations are smooth on G cap Omega; Lean `SmoothTransferRegularity.GRegJ`)
- res:P8.S4.R27.L12: added (Bessel pairing: continuity bound, adjointness with polynomial coefficients, formal adjoint of s C(Y); Lean `B2.LemmaBAny` components `B.PairingContinuityBound`, `B.AdjointnessPolynomialCoefficients`, and `ER.CapAdj`)
- res:P8.S4.R27.D7: changed (D7(c): explicit formula for the period lattices Lambda_{b,s}; normaliser n_v, thresholds Theta^D_i(v) = szD(i)_v, Theta^L_{b,s}(v) = szL(b,s)_v and volumes identified with those written out in res:P8.S4.R07.L1(b),(d))
- rem:P8.S4.R27.D4.RR: changed (b(p) and Gamma_i written out explicitly)

## STILL OPEN

- rem:P8.S4.R27.L12.ledger; proof of `res:P8.S4.R27.L12`: (a), (b) the Bessel pairing lemma (unfolding identity, regularised pairings with phase functions, dilation Jacobian, Fatou's lemma, adjointness of the Bessel transform) and (c) the formal hermitian symmetry of C(Y) for Haar measure; Lean entry points `Formalism.FourierDecayAlt.P.b_any_of_xi` (transitive cone about 3460, of which about 2030 is the Xi-majorant `ReciprocityTheory.ChartRestriction.DS.Xi.xiExists` = res:P8.S4.R31(A)), `Formalism.FourierDecayAlt.P.lemma_B_of_components` (cone about 1000), `Formalism.FourierDecayAlt.P.adjointness_polynomially_bounded` (cone about 90), `Formalism.FourierDecayAlt.P.hermitian_haar_invariance` (277 dominated) with `...CutMP.ER.capacity_adjoint_from_integral`.
- rem:P8.S4.R27.L2.ledger; gauge theorem: normal form of the actual transfer matrix (`Formalism.FourierDecayAlt.P.normal_form_actual`, cone about 3700), gauge construction (`...CutMP.Gauge.GC.genTransfer_of_rotK`, 1021 dominated, cone about 5760; `gTConn_of_rotK`, `second_shift_gauge_holds` 552, `rotation_K_invariance_holds` 76), truncation (`...Gauge.GC.gauge_construction_of_truncation`), descent (`...Gauge.gauge_transition_chain_holds`, `...Gauge.gauge_vector_transition_holds`).
- rem:P8.S4.R27.L4.ledger; (H) `...CutMP.hat_quadratic_operator_holds` (55 dominated, cone about 3230), (B) `...JA.jABddOpQQ_of_ssnRep` (374), `...JA.SSn.Rep.ssnRep_of_polyS` (164), `...JA.SSn.Rep.Core.TC.PR.polynomial_radial_holds` (489), (S) `...JA.star_operator_transfer_holds` (97) with `...JA.group_adjoint_transfer_holds` (16), assembly `...JA.jAdjTrQQ_of_three` (172).
- rem:P8.S4.R27.ledger; statement objects named but not written out: letter operators, slices, orbital vectors of the Gram kernel (`D.vLet`, `D.uwG`, `D.sliceAt`, `D.vecV`, `D.orbJ`), top lift, type projectors, top kernel, class D^+ (`Top.TopLift`, `KB.IsTopLift2`, `Top.TypeProj`, `Top.topOf`, `KB.InDDplus2`); definitions only, each a few to some tens of lines of Lean with further nested definitions (`U.PhiFun`, `C3.AAop`, `D.IsNormCut`, `Top.cW`, `C6.monoM`, `C6.Epart`).

## APPENDIX A REQUESTS

None (`res:A.6.11` covers the elliptic regularity in the multi-order form used; `res:A.6.7`(a) covers centrality and commutation of the Capelli determinants).

## REQUESTS TO OTHER FILES

- P8_S4_f, `res:P8.S4.R07.L6`: part (B) of `res:P8.S4.R27` now cites R07.L6 for its proof (same formal statement `KB.BuiltBounds2Cpt`); whatever remains open in that proof is the open part of R27(B). The recap in R27 uses the notation szD, szL, La, Lad of `res:P8.S4.R07.L1`(d) and the factors beta_g, Gamma_lev of `res:P8.S4.R07.L3`(f) and of the paragraph on built place data; please keep these labels and that notation.
- P8_S4_g, `res:P8.S4.R31`(A): the outline of `res:P8.S4.R27.L12` names the Xi-majorant of R31(A) as an input of the Bessel pairing lemma; R31 comes after R27 (no circularity). Whoever writes the proof of L12 may prefer to place it after R31.
- P8_S4_c, item (1) of `res:P8.S4.R21.ledger` (normal form of the actual transfer matrix, entry `Formalism.FourierDecayAlt.P.normal_form_actual`): the same theorem is Step 1 of `res:P8.S4.R27.L2`; if it is written there as a numbered result, Step 1 of L2 should cite it.

## EDITORS' ITEMS

- Deps of R27 (add R16, R21, P8.S3.R05, R30): dismissed for the printed text (blueprint/deps, not editable here).
- Order violation (review F5, proof of (B) uses R30): applied: the proof of (B) is now the proof of `res:P8.S4.R07.L6`, which follows R30; nothing in this file's proofs uses R30 any more.
- Caveat on the pointer `Final.ma_modelFrameAn` in L5 (i): dismissed; the text says "the first assertion of", which is routine.
- W6 notation merging of D1, D2, D5 with the other chunks: dismissed (cross-file harmonisation); the model objects are now referred to `res:P8.S4.R16.D1`.
- Review F1-F4, F6-F16: already repaired by the referee; nothing unrepaired besides F5 (handled above). No audit flags "proof repair" for this file (audit_P8_d.md: D1, D3, D5 deviations corrected by the auditor; L1-L6, D7, R27 EXACT).
