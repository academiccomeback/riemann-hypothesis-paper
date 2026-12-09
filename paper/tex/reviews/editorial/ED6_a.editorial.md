# Editorial pass ED6_a (2 Dec 2026): P6_S2, P6_S3, P6_S4_a, P6_S4_b, P6_S5_a

All five files were changed; each builds with 0 undefined control sequences and 0 multiply defined labels (builds `<key>_ed2`). Every `\cref` in the five files points to a label that exists in some section file. CRLF line ends are kept (P6_S3 was restored to CRLF after the edit).

## APPENDIX A CITATIONS

**P6_S2**
- `res:A.8.9`: cited in the proof of `res:P6.S2.R06b.L1` ((a), (b): sigma, quasi-periodicity, Legendre's relation; (f): elliptic function with at most one simple pole; (a): the expansion of wp) and in the proof of `res:P6.S2.R06b.L4` (i) (zeta = sigma'/sigma, zeta' = -wp) and (ii) ((d), the addition formula; the sign agrees). Chandrasekharan, Silverman and Whittaker--Watson references dropped.
- `res:A.8.10`: cited in the proof of `res:P6.S2.R06b.L3` (i) ((a), (b)), (ii) ((c), and (a), (c) for the converse) and (iii) ((a), (b), (c)). Not cited in the proof of `res:P6.S2.R06b.L7`, which also uses division polynomials. There the text needs "nP = O if and only if psi_n(P) = 0", with psi_n given by universal formulas that the embedding carries over. A.8.10 (b) states only that the X-coordinates of the non-zero l-torsion points are roots of some non-zero polynomial over F_Lambda.
- `res:A.4.14`: cited in the proof of `res:P6.S2.R06b`, at (i) (part (e)) and at (iii) (parts (a) and (c), with k = Qbar countable). Lang references dropped.

**P6_S3**
- `res:A.7.6`: cited in the proof of `res:P6.S3.R02`: (a) in the paragraph "Hecke operators", and (b) in (h), (i), where it gives the eigenvalues of the inverse double cosets. Also cited in `res:P6.S3.R02.ledger`: (a) and (d) in (i), (e) in (ii). The normalisation agrees with `res:P6.S3.R01` (12): q = N(w) at split w, and B(w) = bc_n(alpha) at inert w, where N(w) = q^2 makes q^(n-1) equal to N(w)^((n-1)/2). R01 (12) is a definition, so it gets no citation.
- `res:A.5.19`: cited in the proof of `res:P6.S3.R04` (a), in `res:P6.S3.R04.ledger`, at Step 5 of `res:P6.S3.R05.L1`, in the proof of `res:P6.S3.R05` (ii) (the integrability statement) and in `res:P6.S3.R05.ledger`.
- `res:A.5.22`: cited in the proof of `res:P6.S3.R03.L2` ((b), (c) = (F1)--(F3)), in Steps 1 and 5 of `res:P6.S3.R03.L3` ((d)) and in `res:P6.S3.R03.ledger` (i) (the bibliography is replaced; the Fischer product is the product <iota., iota.> of the Fock datum).
- `res:A.5.31`: (a) is cited at Step 4 of `res:P6.S3.R05.L1` and in `res:P6.S3.R05.ledger`. (b) is not cited, because its hypothesis differs from what the text has. (b) needs the lower lifts to vanish for every Weil datum with the given splitting character for T, whatever the other character. Step 3 proves the vanishing only for Weil data with the exponents of omega^dagger (Lean `GlobalTheory.PairLift.LowAll`, with both exponents fixed). Part (a), applied with a lower Weil datum that has the characters of omega^dagger, is enough for the deduction, and the text now says so.
- `res:A.6.15` (b): cited at Step 2 of `res:P6.S3.R03.L3` and in `res:P6.S3.R03.ledger` (ii), replacing Helgason. P6_S3 uses the same determinant double cover as A.6.1 (d).
- `res:A.6.20` (c), (d): cited in the proof of `res:P6.S3.R03.L1` and in `res:P6.S3.R03.ledger` (ii).
- `res:A.6.23` (c): cited at Step 2 of `res:P6.S3.R03.L3` and in `res:P6.S3.R03.ledger` (ii).

**P6_S4_a**
- `res:A.6.19` (a): cited at step (c) of the proof of `res:P6.S4.R03.L3` (Knapp dropped). The functional l is regular for the roots of K_tau, which is the hypothesis of the entry.
- `res:A.9.29`: cited in the proof of `res:P6.S4.R02a.L1`. It replaces the earlier citation of `res:A.9.8`, which is Mumford uniformisation, not representability (a slip), and the GIT reference. It is also cited for the dictionary between line bundles and polarisations.

**P6_S4_b**
- `res:A.5.20`: cited at (LZ), inert case, in the proof of `res:P6.S4.R05.L1`, with chi^{-1} in place of chi. The sentence "it has no entry in Appendix A" is removed. For c(1) != 0, (PB) puts Re s > rk A' inside the domain of convergence of the entry. The parity condition gives chi(varpi) = (-1)^b at an inert place.
- `res:A.7.7`: cited at (PB), for the zonal spherical function at a split place.
- `res:A.5.25`: cited in the proof of `res:P6.S4.R05.L4` (iii), split case, replacing Rallis. The entry gives triangularity with non-zero diagonal coefficients in its own normalisation. The formalization's coefficients are in another normalisation, which neither the entry nor the text decodes.
- `res:A.5.21` (c): cited at Step (b) of the proof of `res:P6.S4.R05.L5` (i), at each real place. The Lean declaration is the same as the entry's.
- `res:A.7.11` (a): cited in the proof of `res:P6.S4.R05.L11`, for the central idempotents z_chi.
- `res:A.7.13`: (e) and (d) cited in the proof of `res:P6.S4.R05.L11`, (e) for the series idempotent and (d) at Step 5. (a)--(d) are cited in the closing paragraph of that proof (Digne--Michel and Zelevinsky dropped).

**P6_S5_a**
- `res:A.7.7`: cited at fact (a) of the proof of `res:P6.S5.R03.L5`, removing "it has no entry in Appendix A (an entry is requested)", and in `rem:P6S5a.ledgerR03`. `res:P6.S5.R03.L11`, the other place named in the brief, does not use it: it proves the eigen-identities, and the zonal uniqueness enters only through fact (a) of L5.
- `res:A.7.8`: (b) cited in the proofs of `res:P6.S5.R03.L4`, `res:P6.S5.R03.L5` (fact (b)) and `res:P6.S5.R03.L10` (iii); (c) cited in the proof of `res:P6.S5.R03.L8`, where the I_1 form implies the form used. Both are also cited in `rem:P6S5a.ledgerR03`.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P6_S2 | P7_S5_d (p1) | R08.ledger: cite P7.S5.R19.L3, and P7.S5.R13 instead of "Part VII" | already satisfied | R08.rem (2) cites R19.L3; R07.ledger and R08.rem (1) cite P7.S5.R13 |
| P6_S2 | P7_S5_e (p1) | R08.ledger item (2): cite R19.L3 | already satisfied | as above |
| P6_S2 | P7_S5_f (p1) | state the unitary covariance (I-d) and the two companion relations next to the basic family | applied | R03.rem now states the three relations, read from `TaylorLogMetric.eq22`, `pull`, `Iop`, `Ker.Base.eNat` and `chiFac`, for even N, N'; their proof is cited as P7.S5.R20.L10 |
| P6_S2 | P13_S2_a (p1) | keep R03.rem, its label and objects; (V), (N1), (Theta2), (Theta3) would belong here if written | already satisfied | kept; nothing is written yet |
| P6_S2 | P7_S5_e (p2) | R19.L3 for the twisted injections | already satisfied | |
| P6_S2 | P14_S4_c (p2) | R14f.L3 reduces to Input (I) of R08.ledger | already satisfied | Input (I) is proved (R08.L6, R08.L7); see the chief editor |
| P6_S2 | P3_S4_b (ref. 2) | could define the form <y,y'> in the statement of R08 (ii) | already satisfied | P3_S4_b defines its own form, so the printed statement is unchanged |
| P6_S3 | P6_S4_b (p1) | trivial bound for a bounded non-zero matrix coefficient | applied | R02.ledger (i), in the form of A.7.6 (d) |
| P6_S3 | P6_S6_e (p1) | R02 (d), (j) for every pair (H, chi_H), including the trivial one | already satisfied | any (H, chi_H) is allowed in R01 (1); no change needed |
| P6_S3 | P6_S6_f (p1, F9) | add "(or for c)" to the hypotheses of R05 | needs a writer | The Lean gives (i), (ii) and (iv) for stages for c (`ChainOnto.UpSpan`/`UpAdj`/`LevelLaw`) but no untwisted (iii). The proof of (iv), and through it of (i), uses R04.L1 (a), which is printed for stages for (c, w) only. A writer must first state R04.L1 for stages for c (Lean `thetaLiftChain_fockVector_levelLaws`). |
| P6_S3 | P6_S6_f (p1) | the twisted spherical property off S in R04.ledger (iii) could be closed | obsolete | the ledger has no such item; R04 (a) uses R04.L1 (b) |
| P6_S3 | P6_S4_a (p2) | state the lift and zeta laws for the up-pair relation (`EvenOnto.UpPair`) | needs a writer | entry points `GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions`, `GlobalTheory.EvenOnto.UpPair` |
| P6_S3 | P6_S6_b (p2) | state the archimedean Rallis package for block-rule parameters (`PairLift.PairPar`) | needs a writer | The ledger is closed: the package is R03.L3, for gapped and mirror-gapped theta data (Lean `ArchimedeanRallisFirst` over `DataAR`/`DataARm`). A statement for `PairPar` is not written. |
| P6_S3 | P6_S6_f (p2) | the coefficient comparison could cite P6.S6.R42a.L15--L18 (suggestion) | needs a writer | Citing L18 at Step 3 of R03.L3 would require checking its bound (iii) for discrete-series coefficients; not done |
| P6_S3 | P6_S9_b (p2) | the package should cover the block relation of P6.S9.R06.L15 | needs a writer | as for P6_S6_b |
| P6_S3 | P14_S4_c (p2) | R14b.L4 (4) reduces to R03 (a), (b) | already satisfied | R03 is proved (R03.L3 and the proof of R03) |
| P6_S4_a | P6_S4_b (p1) | a defining unit for real data with all clauses | needs a writer | `RealDat.IsModels` (21 clauses), `IsChain`, `IsThP`, `IsFam`, `LiftRows.Given`, `GoodTypes`, `FWT.QGuard`, `ParameterChoice'` |
| P6_S4_a | P6_S5_a (p1) | a defining unit for real data and (G) | needs a writer | `Formalism.IndefR.Links.RealDat`, `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core` |
| P6_S4_a | P6_S6_a (p1) | the same unit should close P6.S6.R08.ledger (1), (2) | needs a writer | |
| P6_S4_a | P6_S9_b (p1) | vertex datum: ranks and signatures of the row nodes; grid parameters | applied | From `ChiGrid.Vertices.V_is`, `rankV`, `sLen` and `LSp.IsV`: V_{i,j} has rank r+jt+i(r+6) and floor((m-j)/2) negative entries; parameters point to P6.S9.R06.L12 |
| P6_S4_a | P6_S9_b (p1) | (Gap) should read 1 <= l < m | already satisfied | |
| P6_S4_a | P10_S3_a (p1) | R02a.L1: cite the Mumford entry | applied | A.9.29 (and the slip A.9.8 is removed) |
| P6_S4_a | P6_S4_b (p2) | a defining unit for real data with all laws | needs a writer | |
| P6_S4_a | P6_S5_a (p2) | complete the clause lists of the laws and of (G1) | needs a writer | a pointer to P6_S5_a's paragraph "Realisation data" is added to R03.ledger (ii) |
| P6_S4_a | P6_S6_a (p2) | define the realisation data in full in one unit | needs a writer | |
| P6_S4_a | P6_S9_b (p2) | (1) row pairs; (2) align "dependent" with `SepRows.Dep`; (3) F14 | applied | (2): the definition now uses the two `IsLatVac` conditions, and the proof of R02.L7 (ii) is aligned; (1) needs no change; (3) is already satisfied |
| P6_S5_a | P6_S3 (p1) | P6.S3.R04 (b) cites R03.L4; open part of its proof | already satisfied | L4 is proved; the ledger R03 records nothing open |
| P6_S5_a | P6_S6_a (p1) | realisation-data unit should close P6.S6.R08.ledger items | needs a writer | |
| P6_S5_a | P6_S6_f (p1) | R05.L1 inputs (F), (B): cite P6.S6.R42a.L11--L13 | applied | (F) cites L12 (from L11); (B) cites L13 (doubling route); the Lean roots coincide |
| P6_S5_a | P6_S3 (p2) | cite R04.L1--L3 and R05.L1 instead of the S3 ledgers | already satisfied | no file cites those ledgers as open inputs |
| P6_S5_a | P6_S4_b (p2) | good types and guard are now (G5), (G6) | already satisfied | the paragraph and ledger R05 already refer to (G1)--(G7) |
| P6_S5_a | P6_S6_f (p2) | repeat of (p1) | applied | same edit |

## CHANGED RESULTS

- res:P6.S4.R02 — the convention "dependent" that its Reach uses now follows the Lean (`GlobalTheory.SepRows.Dep` = theta function and `IsLatVac`: fixed by H(2u) on the dependence lattice, and by H(u) for u in the image of a split idempotent). The wording of the statement is unchanged.
- res:P6.S4.R02.L7 — in (v), "dependent" now has this Lean meaning; the proof sentence of (ii) is aligned.
- res:P6.S2.R03.rem — a remark: it now states the three transformation laws of the basic family (`TaylorLogMetric.eq22`), with their proof cited as res:P7.S5.R20.L10.
- res:P6.S3.R02.ledger — a remark: (i) now also states the trivial bound in the bounded-matrix-coefficient form of res:A.7.6 (d).

## LEFT FOR THE CHIEF EDITOR

1. P6_S9_b.tex line 156 still calls the package of `res:P6.S3.R03` open "in `res:P6.S3.R03.ledger` and in `res:P6.S6.R10b.Ledger` (ii)". `res:P6.S3.R03.L3` now proves it, for gapped and mirror-gapped theta data. The reduction of the block relation to theta data remains to be written; see the REQUESTS table.
2. P14_S4_c.tex line 601 cites "Input (I) of `res:P6.S2.R08.ledger`". Input (I) is now `res:P6.S2.R08.L6` and `res:P6.S2.R08.L7`.
3. `res:P6.S3.R04` already carries "(or for c)", but its proof of (a) uses `res:P6.S3.R04.L1` (b), and that lemma is stated for stages for (c, w) only. This is the same gap as request F9 on R05. A writer should state R04.L1 (a), (b) for stages for c; the Lean entry points are `GlobalTheory.T.thetaLiftChain_fockVector_levelLaws` and the untwisted spherical lemma `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS`.
4. Possible wording to check in Appendix A: `res:A.5.31` (b) asks the lower lifts to vanish for every Weil datum with the given T-character. The formalization's hypothesis (`GlobalTheory.PairLift.LowAll`) instead fixes both exponents, and (a) only needs one lower datum with the same characters. As worded, (b) cannot be applied where the text uses the tower property, so only (a) is cited.
5. `res:A.8.10` (b) does not cover the use of division polynomials in the proof of `res:P6.S2.R06b.L7`, which needs the "if and only if" and the universality of psi_n under field embeddings. Two ways out: extend the entry, or have L7 use A.8.10 (a), the rationality of the group law over F_Lambda.
6. `res:P6.S4.R05.L4` (i), (ii) and (PB) still cite `res:P6.S3.R02.ledger` (i) for Satake and the trivial bound. They could cite `res:A.7.6` (a), (d) directly. I left them as they are, since the ledger now carries the bounded form.
7. Forwarded from the notes of the Appendix writers in these briefs, not checked here. The proof of `res:P14.S2.R06.L12` (P14_S2_d.tex line 112) has B_w with exponent (n_V-1)/2, which should read (1-n_V)/2 (A.7.6 note). P10_S3_a cites "`res:A.9.7` (g)" for Zarhin's trick, which is `res:A.9.7` (f) (A.9.29 note).
