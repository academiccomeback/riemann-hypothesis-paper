# Closure report: P6_S9_c (second closing pass, 2026-12-02)

Ledger remarks before: 1 (`res:P6.S9.R07.ledger`, 4 items in the pass-1 numbering). After: 1 (same label, rewritten to a single item: existence of a grid datum $G_0$). Build `P6_S9_c_close`: OK, 22 pages (was 17), 0 undefined control sequences, 0 multiply defined labels; every undefined reference is a label of another file present in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S9.R07.ledger | 1. square statements (S1)-(S3) of P6.S7.R22 from the published inputs | (1) | cited res:P14.S4.R16.L3 (S1), res:P14.S4.R16.L4 (S2), res:P14.S4.R16.L5 (S3) in Step 1 of R07; hypotheses checked against (I1)-(I3) ((H2) of rem:P14.S4.R16.hyps = (I2)) |
| res:P6.S9.R07.ledger | 2a. existence of bottom triangles with a constant (TriEx) | (1)+(3) | no longer needed in the Lean form: existence of a bottom triangle (pointer `exists_bottomTri`), bottom = stage (0,0), factor by res:P6.S7.R06 (a) at the grid choice of the choice, constant by (F2); written in the proof of R07.L3; hypothesis (3) of R07.L3 removed |
| res:P6.S9.R07.ledger | 2b. factorisation of the bottom triple integral | (1) | res:P6.S7.R06 (a) (bottom triangles are stage (0,0) triangles) |
| res:P6.S9.R07.ledger | 2c. rationality of the bottom constants from the bottom clause of the field condition (`ratIn_of_definite`, `NumbersIn.bottom`) | (4) | WRITTEN: new lemma res:P6.S9.R07.L5 (vanishing on finite-adelic points by weak approximation, rational parts, separation via the factor), with a paragraph defining rational sums and stating the formal content of the bottom clause |
| res:P6.S9.R07.ledger | 3, move (2): size data with the row size conditions at bare stage data | (1)+(3) | (5.1) of Step 5: (Pi_1) of P14.S2.R31d.L2 + P6.S9.R06a + Step 1 of P14.S4.R16.L2; pointer `evG_exists_sizeRows` |
| res:P6.S9.R07.ledger | 3, move (2): Hida conditions at a realisation datum | (3) | (5.2) of Step 5: clause by clause as in Step 4(a) of P14.S4.R16.L2; pointer `rowTest_setting_dat` |
| res:P6.S9.R07.ledger | 3, move (1): admissible choices with the field condition (extension fields from (I5), test choices) | (1) | (5.3) of Step 5: res:P13.S5.R06 (b) (grid condition), hypotheses checked ((Rec), frame, twist places, characters in Xi(T,f)) |
| res:P6.S9.R07.ledger | 3, move (1) residue: existence of a grid datum G_0 over the real datum | (5) | kept as the single Ledger item |
| res:P6.S9.R07.ledger | 3, move (3): bare completions, copies | (1) | (5.4): res:P14.S2.R31d.L4 and Step 3 of the proof of res:P14.S2.R31d.L2 |
| res:P6.S9.R07.ledger | 3, move (4): complex side | (3) | (5.5): (RT) for R_z is RowTest(z); pointer `rowTest_toCx3` |
| res:P6.S9.R07.ledger | 4 (M1): row embedding, psi_K = f, ConvK = Conv_f | (3) | part (M1) of new lemma res:P6.S9.R07.L4 (model law of H_E stated, definitions compared) |
| res:P6.S9.R07.ledger | 4 (M2): sum of sigma_0(c_g) g_E = id | (4) | WRITTEN: (M2) of res:P6.S9.R07.L4 |
| res:P6.S9.R07.ledger | 4 (M3): semilinearity and equivariance of Theta_mu o j_X | (4) | WRITTEN: (M3) of res:P6.S9.R07.L4 (action tie, res:P6.S6.R42.L18 (d), centrality of e_0, model laws) |

## CHANGED OR ADDED RESULTS

- res:P6.S9.R07.L4 -- added: three properties (M1)-(M3) of a real datum under the core condition (and rapid decay for the equivariance in (M3)).
- res:P6.S9.R07.L5 -- added: for a bottom triangle with rational sums and a factor lambda, lambda(t)/lambda(t_0) lies in sigma_0(L^x).
- res:P6.S9.R07.L3 -- changed: hypothesis (3) (TriEx in grid form) removed, old (4) renumbered (3); a correctly proved stronger form of `GlobalTheory.RowClaim.twisted_local_factor_ratio_holds` (bottom triangles and their factors now come from res:P6.S7.R06 (a)).

## STILL OPEN

- res:P6.S9.R07.ledger; existence of a grid datum G_0 with constants (1, C_F, b) over the real datum of a realisation datum on a bare completion with the Hida conditions (places of the grid, grid characters with prescribed infinity types and ramification (G1), vertex spaces with prescribed ranks, signatures and self-dual lattices); Lean: first component of `GlobalTheory.RowEx.twisted_grid_existence_of_identity` (cone about 9,300, mostly the grid-choice construction of (C1) of P13.S5.R06), namely `GlobalTheory.RowEx.GridExPf.exists_places_of_cls` (cone about 600), `GlobalTheory.ChiGridModel.nonempty_gridData_iff`, `GlobalTheory.ChiGridModel.exists_gridData`, `GlobalTheory.GridChars.nonempty_chars` (about 770), `GlobalTheory.ChiGridModel.nonempty_vertices` (about 570); size of the part to write: about 1,900 declarations in all.

## APPENDIX A REQUESTS

None (weak approximation at the real places is res:A.4.4 (b); existence of Weil representations is res:A.5.1).

## REQUESTS TO OTHER FILES

- P6_S6_b.tex, definition of the field condition before res:P6.S6.R10c: it says "the bottom norms of the squares lie in sigma_0(L)"; the formal clause (`NumbersIn.bottom` = `BottomIn`) is: if a bottom triangle for (i,j) exists, some bottom triangle for (i,j) has rational sums (theta integrals of monomials at finite-adelic points in Omega sigma_0(L), Omega' sigma_0(L)). res:P6.S9.R07.L3/L5 state and use this form (paragraph before res:P6.S9.R07.L5); the definition should print it.
- P6_S6_a.tex, res:P6.S6.R08 (H5) / rem:P6.S6.R08.ledger: the model laws of H_E, of the action g_E, of j_X and the chain law of Theta_mu are stated in the proof of res:P6.S9.R07.L4 ((L_E), (L_Gamma), (L_Theta), (L_X)); they could be printed in the definition of a real datum.
- P6_S6_e.tex, res:P6.S6.R42.L18: (d) is used in res:P6.S9.R07.L4 for a real datum satisfying the chain, level and model laws of (H5) (its Lean, `GlobalTheory.ChainLiftEquiv.thDn_shift`, has exactly these hypotheses and the Schur relation); the statement could say that (W1) enters only through these laws.
- P6_S7_d.tex, res:P6.S7.R22.use: the square statements are now supplied by res:P14.S4.R16.L3, res:P14.S4.R16.L4, res:P14.S4.R16.L5 (cited in Step 1 of res:P6.S9.R07); the existence of bottom triangles named there enters through res:P6.S7.R06 (a).
- P13_S5_c.tex, rem:P13.S5.R11.L4.ledger (Q11): at a grid choice with numbers in sigma_0(L), a bottom triangle with a constant is obtained from `exists_bottomTri`, res:P6.S7.R06 (a) and (F2), as in the proof of res:P6.S9.R07.L3, without the first-occurrence non-vanishing.
- A file of Part VI, Section 7 or P13_S5_b.tex (near res:P13.S5.R06): a lemma "grid data with constants (1, C_F, b) exist over every level-character datum satisfying the level conditions" would close the last item of res:P6.S9.R07.ledger.

## EDITORS' ITEMS

- Review residual "R07 (a), (b) established modulo Ledger items": APPLIED for (a) (now complete: items 1, 2, 4 closed) and for (b) except the existence of a grid datum (kept as the single Ledger item).
- Audit audit_FA6_07.md (res:P6.S9.R07, character frame written $\mathsf f$ to avoid the clash with f = [E^+:Q]): APPLIED and kept; the new Step 5 text writes the frame as $\mathsf f$ throughout. Audit reports 0 proofs needing repair.
- Evidence file: no further lines addressed to the editors.
