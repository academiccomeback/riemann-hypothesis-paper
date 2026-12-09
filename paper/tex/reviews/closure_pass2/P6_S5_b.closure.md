# Closure report: P6_S5_b (second closing pass, 2 Dec 2026)

Units P6.S5.R08, P6.S5.R11 (lemmas L1 to L15), P6.S5.R12 (new lemmas L1 to L3). This report lists only what this pass did; the first pass is in reviews/closure_pass1/P6_S5_b.closure.md.

Ledger remarks before this pass: 2 (rem:P6.S5.R11.ledger, rem:P6.S5.R12.ledger). After: 2, both narrowed. res:P6.S5.R08 ("Per-lift ledger") is a numbered result, not a Ledger remark; untouched. Build: OK, 35 pages (29 after pass 1), 0 undefined control sequences, 0 multiply defined labels; all 28 distinct undefined references are labels of other files present in label_index.tsv.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S5.R12.ledger | (R12a) the bound e^{lowB_j} Re maj_v(z,z) <= norm(w_{C,v}(z))^2 at v != v_0: its reduction to the Galois output of the rational theta lift (lowForm_six, 32 declarations) | (4) | WRITTEN: new res:P6.S5.R12.L1 (spectral lower bound off the kernel of a projected map), res:P6.S5.R12.L2 (kernels of maps compatible with semilinear embeddings), res:P6.S5.R12.L3 (lower bound for projected theta lifts at an embedding over K, from R11); the paragraph "The other places" of the proof of R12 rewritten as Objects and Steps (O1) reduction to forms (majorant = |P_0|^{-1} cs_{sigma_v}, conjugate lift norm, orthogonality to the kernel), (O2) statement of the Galois output (G1)-(G3), (O3) embeddings over K (conjugate forms, identification of the conjugate lift with varpi_sigma o theta^sharp, self-adjointness of the good projector, L3, L2, unitarity), (O4) embeddings not over K by complex conjugation, (O5) conclusion. |
| rem:P6.S5.R12.ledger | (R12b) the Galois output (G1)-(G3) itself (conjRatLift5, about 620 declarations) | (5) | STILL OPEN; the remark is rewritten to this item alone: precise statement now in Step (O2), inputs (point conditions of the geometric half), proof steps with sizes; the heart is the Galois transport of the one-map row (oneMap_of_ext_ofFive, 382 declarations). |
| rem:P6.S5.R11.ledger | (Core) the core conditions (D1) of the realisation datum | (5) | STILL OPEN; no unit of the paper defines them (checked against the label index of 2 Dec; Part XIV states that the indefinite realisation is not unfolded to primitive notions). The remark now lists the clauses of the six groups (C1) level, (C2) group, (C3) family, (C4) model, (C5) chain, (C6) theta-pair conditions, as read in the formalization (explicitly a description, not a definition), and names what is not unfolded further. The setting sentence is updated accordingly. |

## CHANGED OR ADDED RESULTS

- res:P6.S5.R12.L1 — added: spectral lemma, m norm(w)^2 <= norm(varpi Theta w)^2 for w orthogonal to ker(varpi Theta), given a spanning family of parts on which Theta Theta^* is a scalar >= m (first root GlobalTheory.mul_norm_sq_le_norm_proj_apply_sq_of_spanning_parts, statement exact).
- res:P6.S5.R12.L2 — added: ker Psi lies in the span of j(ker theta) for Psi o j = j' o theta with j(U) spanning and j' preserving independence (first root GlobalTheory.ker_le_span_image_ker_of_semilinear, statement exact).
- res:P6.S5.R12.L3 — added: e^{lowB_j} norm(w)^2 <= norm(varpi theta^sharp w)^2 on (ker varpi theta^sharp)^perp for a theta lift theta^sharp of a lift datum for (j, mu_0, sigma) at the trivial level, a self-adjoint idempotent varpi, spanning type parts and H_j(sigma) = H_j(sigma_0) (the part of GlobalTheory.LowForm.conjLift_lower_six that follows from R11; the formal statement starts from a conjugate datum and first writes its lift as projH o T; said after the \Lean line).
- res:P6.S5.R11 — changed (wording only, in the setting): "its core conditions are not unfolded in this paper" now reads "are not defined to primitive notions in this paper (their clauses are listed in rem:P6.S5.R11.ledger)"; no mathematical change to the setting or to any statement of R11 and L1-L15.
- res:P6.S5.R12 — statement unchanged; proof of (eq:P6S5R12.lowform) rewritten (Steps (O1)-(O5)).

## STILL OPEN

- rem:P6.S5.R12.ledger; the Galois output (G1)-(G3) of the rational theta lift (unique rational lifts; at every embedding over K a conjugate datum whose lift is identified, up to a unitary operator, a central element of G and a phase, with the rational lift; compatibility with complex conjugation), used in Step (O3)/(O4) of the proof of res:P6.S5.R12; Lean entry points GlobalTheory.LowRow.GalOut, GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation = GlobalTheory.ConjRatLiftFive.conjRatLift5 (dominated subtree 617), heart GlobalTheory.GalOne.oneMap_of_ext_ofFive (382), GlobalTheory.GalOne.identity_of_frConst_ofFive (142); size about 620 declarations.
- rem:P6.S5.R11.ledger; the core conditions (D1) of the realisation datum are not defined to primitive notions in the paper (their clauses are listed in the remark; the bridge realisation of the row-side family with its family tie and coefficient ties, the multiplicity-space maps of the chain and the level pairs of the face are not unfolded); Lean entry points GlobalTheory.Hk3.Core, Formalism.IndefR.Links.LevCh.Is, Formalism.IndefR.Links.RealDat.{IsGrp, IsFam, IsModels, IsChain, IsThP}, Formalism.IndefR.Bridge.FamTie; size: about 240 declarations in Formalism.IndefR.Links.RealDat, clause definitions in LinksChar.lean lines 98-339 and LinksDefs.lean lines 388-466.

## APPENDIX A REQUESTS

None from this pass.

## REQUESTS TO OTHER FILES

- Part XIV (P14_S4_e res:P14.S4.O00b, P14_S4_g res:P14.S4.D07a, or P14_S2_i res:P14.S2.R30ba): a defining unit for the real datum of the indefinite realisation and its six core conditions; the clause list now printed in rem:P6.S5.R11.ledger can serve as its outline. It would close rem:P6.S5.R11.ledger here and the corresponding ledger of P6_S5_a.
- Part XIV, near res:P14.S4.D06 (the one-map row): a unit proving the Galois output (G1)-(G3), as stated in Step (O2) of the proof of res:P6.S5.R12 (GlobalTheory.ConjRatLiftFive.conjRatLift5); it would close rem:P6.S5.R12.ledger. The same Galois transport of the one-map row is also an open sub-engine of rem:P14.S2.R31e.L1.ledger (4).

## EDITORS' ITEMS

- None outstanding: the three lines of the evidence file addressed to the editors (lines 27, 78, 102) were settled in pass 1 (dismissed as blueprint-only, or applied as a check). Nothing applied or dismissed in this pass.
- Statement audit of 1 Dec (reviews/audit_FA6_02.md): its corrections to res:P6.S5.R08 and res:P6.S5.R11.L3 are in the text and were kept.
