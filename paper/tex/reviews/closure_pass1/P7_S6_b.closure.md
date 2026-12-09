# Closure report: P7_S6_b (unit P7.S6.R12, lemmas L1 to L4)

Ledger remarks before: 1 (res:P7.S6.R12.Ledger, five items). After: 1 (the same label, rewritten; it now contains only
the proof of res:P7.S6.R12.L3 (iv), i.e. the old items (1) and (2)). Build: `build_section.py ... --name P7_S6_b_close`
OK, 15 pages (12 before), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt;
57 undefined references, all to labels of other files that are in label_index.tsv.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S6.R12.Ledger | (1) five kernel laws at true chains (`GlobalTheory.T.fivePointLaws_trueChains`, 1,961 declarations, of which the integral p-adic moments `GlobalTheory.MomTop.jetMoments`, 1,599) | (5) still open | kept in the rewritten Ledger as part of the proof of L3 (iv); the classical input (simplicity of H^0(lambda) in the closed lowest alcove) is now cited (Jantzen) and recorded as proved in the formalization (`GlobalTheory.Alc.inducedSimpleLowestAlcove`); Appendix A request below |
| res:P7.S6.R12.Ledger | (2) five laws => stability package (`GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain`, 324 declarations) | (5) still open | kept in the rewritten Ledger, with the formal route (point models, coordinates with Weyl value lattices, point kernels, transfer of the laws) and the mechanism of (U) as read from `GlobalTheory.LvT.UKS.ukSharp` |
| res:P7.S6.R12.Ledger | (3) identifications of the constructions: (a) HC parameters and top places of D(I,l,Z) are those of B; (b) chain of X(u,mu) = chain of the chain input of I at (u,mu), host field, prime T_u, injective matrix map on stabilisers; (c) positions, tau_w and seen marks of X(u,mu) = those of X(u) | (3) routine (definitional) | L3 (iii), (ii), (v): one sentence each with pointers (`mem_tops`, `Base.mem_wts_tops`, `wtSigns_assemble_iff`; `TrueLaws.dat_ch`, `StabOrder.stabUnit_of_chainIn`; `TrueStep0.step0Tie_trueCols`) |
| res:P7.S6.R12.Ledger | (4) step-zero Hecke and norm operators at true columns (`uop_mem`, `uop_eCls0`, `ulist_eCls0`, `nm_eCls0`) | (4) real argument | written: new lemma res:P7.S6.R12.L4 (placed before L3), with proof; L3 (v) cites it |
| res:P7.S6.R12.Ledger | (5) transport for (c) (`GlobalTheory.Fc.Sg.baseSigns_of_bPt`, `GlobalTheory.Fc.Cv.view_at_built`) | (1) written elsewhere | res:P7.S6.R15.L8 (P7_S6_c.tex, Transport to constructed points; it includes the sign law at constructed points); the proof of res:P7.S6.R12 (c) now applies it, hypotheses checked |

## CHANGED OR ADDED RESULTS

res:P7.S6.R12.L4 — added: Step-zero Hecke and norm operators at true columns ((a) U_v preserves the step-0 forms of every chain X(u,mu); (b) under the conditions of a column input, the twisting isomorphism tw_{u,mu} intertwines U_v and Nm_v of X(u,mu_0) = X(u) and of X(u,mu), on all of F_0(C_u)).

(No printed statement of an existing result was changed. Proofs changed: L3 (ii), (iii), (iv), (v) and the proof of res:P7.S6.R12 (c); the Ledger remark was rewritten.)

## STILL OPEN

- res:P7.S6.R12.Ledger; what: the proof of res:P7.S6.R12.L3 (iv), that the chains X(u,mu) of the true columns satisfy the stability package (F1), (F2), (F3), (C), (U) of res:P7.S6.R12.L1; (a), (b), (c) of res:P7.S6.R12 depend on it through L3 (vi). Lean entry points: (1) `GlobalTheory.T.fivePointLaws_trueChains` = `GlobalTheory.LvT.Built.TrueLaws.laws_true_fam` (dominates 1,961 declarations; inside it `GlobalTheory.T.kernelJets_levelPlace_integralMoments` = `GlobalTheory.MomTop.jetMoments`, 1,599, with `GlobalTheory.MomFin.moments_fin`, `GlobalTheory.MomN.exists_per`, `GlobalTheory.MomN.transPrime_int`, `GlobalTheory.MomT.jetMoments_of_unitPeriod`; the kernel bounds `GlobalTheory.T.trueChainKernels_bound_levelPrimePlaces` (26), `GlobalTheory.T.trueChainKernels_bound_conjugatePrimePlaces` (32); the Hecke law `kernelCondition_at_row_family` (86)); (2) `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (dominates 324; point models `GlobalTheory.T.exists_levelPrimePointModel_realisation` 63, coordinates `GlobalTheory.T.exists_coordinates_valueLattices_eq_weylLattices` 59, point kernels, law transfers, `GlobalTheory.LvT.formsStable_of_tgtEq`, `GlobalTheory.LvT.levelChainUOperatorCommutation_of_pointPairLaw`, `GlobalTheory.LvT.UKS.ukSharp`). Size: about 2,285 declarations in all. The built datum, its inputs (chain, at-T, period, form inputs) and the point models are records of the formalization that the paper does not define; a write-up would need them (they are listed in the Ledger).

## APPENDIX A REQUESTS

Proposed entry (simplicity of the induced module in the closed lowest alcove).
Let p be a prime, k a field of characteristic p, N >= 1, and lambda = (lambda_1 >= ... >= lambda_N) in Z^N a dominant weight of GL_N such that lambda_a - lambda_b + (b - a) <= p for all 1 <= a < b <= N (equivalently <lambda + rho, alpha^vee> <= p for every positive root alpha: lambda lies in the closure of the lowest p-alcove). Then the induced module H^0(lambda) = ind_B^G(lambda) of G = GL_N over k (the dual Weyl module nabla(lambda)) is non-zero and simple as a G-module: its only G-submodules are 0 and H^0(lambda). Form used in the formalization: after twisting by a power of the determinant so that lambda is polynomial, H^0(lambda) is realised as the subspace nabla(lambda) of the polynomial ring k[x_{ab} : 1 <= a, b <= N], and a G-submodule is a k-subspace M with g.(A (x) M) contained in A (x) M for every commutative k-algebra A and every g in GL_N(A) (`GlobalTheory.Published.IsGLSubmodule`). Reference: J. C. Jantzen, Representations of Algebraic Groups, 2nd edition, Mathematical Surveys and Monographs 107, American Mathematical Society, 2003, Part II, Chapters 5 and 6 (the linkage principle and its corollary that H^0(lambda) = L(lambda) for dominant lambda in the closure of the bottom alcove). The formalization proves the statement: `GlobalTheory.Alc.inducedSimpleLowestAlcove` (statement `GlobalTheory.Published.InducedSimpleLowestAlcove`, used through `GlobalTheory.T.weylModule_simple_closedLowestAlcove`). Used in: res:P7.S6.R12.Ledger item (1) (inputs of the kernel bounds KerBar, KerP); per the blueprint (APPENDIX A LIST, line 2726) also inside the proof of P9.S9.R12.

## REQUESTS TO OTHER FILES

- `P14_S2_j.tex`, rem:P14.S2.R31b.ledger (records of the column input not unfolded): res:P7.S6.R12.L4 and res:P7.S5.R19.L3 use the following features of step 0 of the twisted column chains of a column input: classes = orbits of the step-0 group on decorated points with fixed representatives; free action (level law); transports depending only on the unitary component and the character value; decoration = O_E-lattice with linear forms at the positions; up-moves and dilations acting on decorations; the class bijection between tuples preserving decorations of representatives. If the column input is ever unfolded, these should be among the stated properties.
- Appendix A file (P15): add the entry proposed above (no existing res:A.* entry covers it; the blueprint lists `GlobalTheory.Published.InducedSimpleLowestAlcove` as UNASSIGNED).

## EDITORS' ITEMS

- Evidence, disagreement 2, and review F1 (move res:P7.S6.R12 (c) and L3 to Part XIV, or the definitions of column inputs before Part VII): dismissed in this file: an order change across Parts cannot be made inside the file; all cross-references resolve, and rem:P7.S6.R12.cmp (1) records that (c), L3 (and now L4) belong logically to Part XIV.
- Evidence, disagreement 5 (`GlobalTheory.Published.InducedSimpleLowestAlcove` unassigned to Appendix A): applied (Ledger cites Jantzen and the formal proof; Appendix A request above).
- Evidence, "results used that are not in the unit's deps" (P3.S4.R02, P3.S4.R12, P14.*): dismissed (blueprint-only).
- Evidence, disagreement 3 (twisted bound for every tuple, a != 0, equality): no change needed (statement (b) and rem:P7.S6.R12.cmp (2) already say it).
- Review F2 (L3 (iv) ledgered; split of `fivePointLaws_trueChains` and `sharpBound_stability_latticeColumnChain` not delivered): not repaired; it is the single remaining open item.
- Review F4 remainder and the referee's Ledger items (3), (4) and the transport of (4): applied (resolved as items (3), (4), (5) above).
