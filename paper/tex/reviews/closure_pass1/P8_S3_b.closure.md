# Closure report: P8_S3_b (unit P8.S3.R11), job P8_S3_a+1, 2026-11-30

Ledger remarks before: 4 (five items). After: 0. Build: OK, 42 pages (was 32), 0 undefined control sequences, 0 multiply defined labels, 7 undefined references (other files only), one pre-existing overfull box of 14pt.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S3.R11.Ledger1 | bijection between the bad structured isomorphisms C_{Z0 p} -> C_{Z0' p'} and the lifted isomorphisms X related to the lattices; role of the normalisation of the lifting matrix (proof of L2(d), step (i)) | (4) | added res:P8.S3.R11.L13 (triangularity criterion, with the duality claim for finite O-modules) and res:P8.S3.R11.L14 (the bijection, Steps 1-6 following `P.A5x9.countId`), placed before L2; step (i) of the proof of L2(d) cites L14; remark removed |
| res:P8.S3.R11.Ledger2 | number of structured isomorphisms of bordered matrices, border phases, regrouping into I(Z,Z';c) (proof of L3(a)) | (4) | added res:P8.S3.R11.L15 (bordered matrices; abstract step on modules with two surjections, following `P.A5x8.card_iso_big`, `iso_card`), placed before L3; regrouping written in the proof of L3(a); remark removed |
| res:P8.S3.R11.Ledger3 (1) | orbital sum at diag(theta J_s, c) as the hyper-Kloosterman oscillatory integral, amplitude on the diagonal (proof of L4(c)) | (4) | structured proof of L4(c), Steps 1-8 (coset parametrisation, Hessenberg form, second-order determinant expansion, one-term identity, amplitude and its invariance, sum over xi, sum over u, diagonal), following `OrbitalIntegralReduction.fa_oscReduction` (205 dominated declarations); remark removed |
| res:P8.S3.R11.Ledger3 (2) | head test function and its admissibility (proof of L4(d)) | (4) | structured proof of L4(d), Steps 1-2 (block parametrisation of the cosets of a concatenated point; bi-invariance, support, local constancy via a perturbation lemma), following `P.head_reduction_lemma` (113 dominated declarations) |
| res:P8.S3.R11.Ledger4 | lattice bookkeeping of the cross-term vanishing; role of the support hypothesis (proof of L5(h)) | (4) | full proof of L5(h): steps (h1)-(h5) and the averaging over a finite group of characters, following `P.HenselRootsBounded.crossVanish`; the support hypothesis z^{-1}-(zeta z)^{-1} in O is used only for s = 1; remark removed |

## CHANGED OR ADDED RESULTS

- res:P8.S3.R11.L13 added: triangularity criterion (a (kappa+1)-triangular isomorphism is kappa-triangular iff lambda_{Z',kappa}(v') = lambda_{Z,kappa}(v) on the vectors with lambda_{Z,j}(v) = 0 for j > kappa); Lean `A5.TTStep` (printed for a local datum and integral Z, Z').
- res:P8.S3.R11.L14 added: bijection between bad structured isomorphisms and the elements of X related to the lattices; Lean `P.A5x9.countId` (printed for a local datum).
- res:P8.S3.R11.L15 added: #Iso of two bordered matrices equals the number of isomorphisms theta of the base cokernels with alpha_2 theta = alpha_1 and theta(beta_1) = beta_2; Lean `P.A5x8.card_iso_big`.
- No existing printed statement was changed (L2, L3, L4, L5 keep their statements; only their proofs changed, and the paragraph "Triangular isomorphisms" before L13 defines kappa-triangularity for all O-linear isomorphisms, consistently with the definition inside L2).

## STILL OPEN

None in this file.

## APPENDIX A REQUESTS

None. (Classical facts used are cited in the text by name: orthogonality of characters of finite abelian groups, double-annihilator duality for finite abelian groups, Hensel's lemma; each is proved in the formalization and pointed to.)

## REQUESTS TO OTHER FILES

- P16_S13_a.tex (Appendix B, concordance table): the rows citing `res:P8.S3.R11.Ledger1`, `res:P8.S3.R11.Ledger2`, `res:P8.S3.R11.Ledger3`, `res:P8.S3.R11.Ledger4` refer to labels that no longer exist (the remarks were resolved and removed). Replace them by rows for the new lemmas `res:P8.S3.R11.L13` (`A5.TTStep`, `P.triple_form_recursion`), `res:P8.S3.R11.L14` (`P.A5x9.countId`), `res:P8.S3.R11.L15` (`P.A5x8.card_iso_big`), and drop the Ledger rows; the content of Ledger3 and Ledger4 is now in the proofs of L4(c),(d) and L5(h).
- label_index.tsv (regeneration): remove the four Ledger labels, add L13, L14, L15.

## EDITORS' ITEMS

- Evidence line 27 ("The editors should number these and re-run the order check (W9)"): APPLIED. The lemmas carry labels L1-L15; order re-checked (L13 uses L1(b); L14 uses L1(b) and L13; L2 uses L14; L15 is self-contained; L3 uses L15 and L1); the orientation paragraph lists L1, L13, L14, L2, L15, L3, ..., L12 in file order.
- Referee report, "Not repaired (outside the chunk): notational overlap between this subsection (\mathcal K local ring, \mathcal G local kernel, \mathcal L) and R05.D1": DISMISSED. The dictionary sentence of the tower-data paragraph resolves the clash locally; a global renaming would change P8_S3_a and P8_S3_c and is not a closing edit.
