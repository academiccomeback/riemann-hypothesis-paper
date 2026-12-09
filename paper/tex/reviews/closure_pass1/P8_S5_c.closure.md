# Closure report: P8_S5_c (unit P8.S5.R06)

Closing editor, job P8_S5_b+1, 2026-11-30. Ledger remarks before: 1 (the remark after res:P8.S5.R06, items (L1) to (L9) as printed). After: 1 (same remark, items (L5) to (L9) open; the numbering of the open items is kept).

Note on numbering: the printed Ledger of the first draft listed (L1) compatible stabiliser measure, (L2) norm expansions, (L3) real representatives, (L4) scalar relation, (L5) typed local orbit volume, (L6) Formula C, (L7) pinned volumes, (L8) rows sum and row form, (L9) finiteness of L11 (nine entries; the evidence file of the first draft numbered them differently). The table uses the printed numbering.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| Ledger remark after res:P8.S5.R06 | (L1) existence of a Haar measure on the stabiliser compatible with mu and the Siegel-Weil measure (L2 (a)) | (4) real argument | written in the proof of res:P8.S5.R06.L2 (a): orbit, invariance, local finiteness, non-vanishing (density bound 1+O(q^-2)), Weil's quotient theorem |
| Ledger remark after res:P8.S5.R06 | (L2) norm expansions of the generic and non-generic sets (L6 (ii)) | (1) written elsewhere | cited: res:P8.S2.R06 (C) and Claim (i); the verification of (N1)-(N3) for the main line is the item of res:P8.S2.R06.Ledger, where it belongs |
| Ledger remark after res:P8.S5.R06 | (L3) real representatives with D-frame pairs (L7 (i)) | (4) real argument | written in the proof of res:P8.S5.R06.L7 (i), Steps 1 to 4 |
| Ledger remark after res:P8.S5.R06 | (L4) scalar-relatedness is an equivalence relation, independent of representatives (L7 (vi)) | (4) real argument | written as new Lemma res:P8.S5.R06.L12 (with the definition of a pair of flags); L7 (vi) cites it |
| Ledger remark after res:P8.S5.R06 | (L5) local orbit-volume identity at the typed places, first part of (M12) | (5) still open | kept; entry point corrected (locMassTyp via inTypedC_loc; sdLocX_holds only gives local self-duality) |
| Ledger remark after res:P8.S5.R06 | (L6) Formula C below its top level | (5) still open | kept; structure of the Lean proof and size added |
| Ledger remark after res:P8.S5.R06 | (L7) pinned volumes of generic terms (L9) | (5) still open | kept; size added |
| Ledger remark after res:P8.S5.R06 | (L8) rows sum and row form below top level | (5) still open | kept; sizes added |
| Ledger remark after res:P8.S5.R06 | (L9) remaining finiteness statements of L11 | (5) still open | kept; components and sizes added |

## CHANGED OR ADDED RESULTS

- res:P8.S5.R06.L12 — added — the scalar relation of flags (pair (P1)-(P3), corank one, scalar) is an equivalence relation on the lifts with G(F,F') != 0, independent of the representatives up to N_Lambda(F) x N_Lambda(F''); with the Gram determinant (-1)^{rho+1} G(F,F') (first Lean root Formalism.L2.SG.Corank.ScalarEquivG; part (iii) from Formalism.L2.SG.Corank.ScalarRepFree / scalRel_move, stated in the general setting of scalRel_move with F''' in Phi_0).

(No printed statement of an existing numbered result was changed. Proofs changed: res:P8.S5.R06.L2 (a), res:P8.S5.R06.L4 (M12) attribution, res:P8.S5.R06.L6 (ii), res:P8.S5.R06.L7 (i) and (vi).)

## STILL OPEN

- Ledger remark after res:P8.S5.R06, (L5); local orbit-volume identity M_v/lambda_v = mu^K_v mu^natural_v/(mu^S_v mu^{S'}_v) at typed places (res:P8.S5.R06.L4, (M12)); locMassTyp (about 360 dominated, cone about 600), via Formalism.L2.SG.Pf.MassDataX.inTypedC_loc and typedAll_of.
- Ledger remark after res:P8.S5.R06, (L6); Formula C below its top level (res:P8.S5.R06.L8): counting isomorphism, rational pair, gluing masses, Jordan mass, local densities at all places; Formalism.L2.SG.Pf.Cnt.formulaCT_of, counting_iso_inverse, AtD.densAllAt_of, Formalism.L2.SG.Pf.formulaExplicitAt_of, DualityBasisChange.frameBasisL_holds; cone about 5100.
- Ledger remark after res:P8.S5.R06, (L7); pinned volume of generic terms (res:P8.S5.R06.L9); Formalism.L2.SG.Closed.volume_determined (about 280 dominated, cone about 3900), VolPinAsm.dictC_holds, StabilizerCovolume.covolOne3C_holds.
- Ledger remark after res:P8.S5.R06, (L8); rows sum and row form below top level (res:P8.S5.R06.L10); RowsAbsX.rowsSum_of_val (146 lines, cone about 900), Pf.amplitude_lower_bound_real (cone about 2600), Pf.rowFormC_of_leaves3 (cone about 4200), GlobalTheory.CarrierGap.vIndepAtAllP_ofG (126 lines, cone about 15600).
- Ledger remark after res:P8.S5.R06, (L9); finiteness of the fibres of terms, independence of corank and scalar relation from the lifts, positivity of v^u_N, v^u_H (res:P8.S5.R06.L11); Formalism.L2.SG.Pf.finX_of_neat, FinXP.fibFin_holds, FinXP.pairIndep_of with KernelOfEmbedding.IotaKer_holds, Closed.VolPosC_holds (cones about 700, 740, 1000).

## APPENDIX A REQUESTS

1. Witt's extension theorem for hermitian forms (used in res:P8.S5.R06.L2 (a), res:P8.S5.R06.L7 (i)); the complete proposed entry is in reviews/closure/P8_S5_b.closure.md, APPENDIX A REQUESTS, item 1 (same entry; the case R = C with complex conjugation is the one used in L7 (i)).
2. Weil's theorem on invariant measures on homogeneous spaces (used in res:P8.S5.R06.L2 (a)). Proposed entry: "Let G be a locally compact, second countable group, H a closed subgroup, mu a Haar measure on G. If the homogeneous space G/H carries a non-zero G-invariant Radon measure nu, then the modular functions of G and H agree on H, and there is a unique Haar measure mu' on H such that for every measurable f >= 0 on G, the integral of f dmu equals the integral over G/H (with respect to nu) of the inner integral over H of f(gh) dmu'(h). If G acts continuously on a locally compact space X and the orbit map G/H -> Gx_0 (H the stabiliser of x_0) is a homeomorphism onto a locally closed orbit, a G-invariant Radon measure on X carried by the orbit gives such a nu." Reference: N. Bourbaki, Integration, Chapter VII, section 2 (measures on homogeneous spaces; quasi-invariant and invariant measures); also A. Weil, L'integration dans les groupes topologiques et ses applications. The formalization proves the form used as PI.VolStabS.weil_orbit_u.

## REQUESTS TO OTHER FILES

- P8_S2_b.tex, res:P8.S2.R06.Ledger: the verification of (N1)-(N3) for the Levi-label data of the main line (entry point Formalism.L2.SG.RowsConc.normExpSatTied_holds) is now relied on by res:P8.S5.R06.L6 (ii); it should be resolved there (the item was removed from this file's Ledger as belonging to that remark).
- P8_S2_a.tex (res:P8.S2.R01, (O4)): the paper defines s_0 and the scalar condition for a triple (F', F'', beta) but not the pair conditions (P1)-(P3) of the formalization (IsPair, with IotaCompat); res:P8.S5.R06.L12 now defines them. It would be cleaner to add the definition of a pair of flags to (O4) and to cite it from P8_S5_a ("scalar pairs") and P8_S5_g ("a pair of flags").
- Appendix A (P15): add the entries requested above.

## EDITORS' ITEMS

- Review finding 11 / remark "Roots of the blueprint not covered by this unit" (three blueprint roots not used by the proof of P8.S5.R06): dismissed here as blueprint-only (D: do not act on blueprint-only items); the remark is not a Ledger and does not claim a missing step of this unit's proof. The editors should decide whether to delete the remark or to point it to the unit that states those three results.
- First-draft entry point of (L5) wrong (sdLocX_holds instead of locMassTyp via inTypedC_loc): applied (text of L4 (M12) and Ledger corrected).
- Witt's theorem without Appendix A entry: applied as an Appendix A request (above).
