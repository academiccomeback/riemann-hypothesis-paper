# Closure report: P6_S6_a (second closing pass, job P6_S6_a, 2026-12-02)

Ledger remarks before: 2 (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`). After: 1 (`rem:P6.S6.R08.ledger`, rewritten to three groups of definitions). The label `rem:P6.S6.R10a.ledger` now sits on an ordinary remark ("The components of R10a") that points to where each object of R10a is defined and to the R08 Ledger for what remains. Every remaining item is a definition (data and laws of the formalization), not an argument. Two definitions added: `res:P6.S6.R08.D1` and `res:P6.S6.R10a.D1`. Build `P6_S6_a_close2`: OK, 40 pages (was 32), 0 undefined control sequences, 0 multiply defined labels, every `\cref` label is in the file or in `label_index.tsv`, 8 overfull boxes > 10pt (max 40pt, all pre-existing).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R08.ledger | (1) family datum, real datum, face as records (FamIn 17, RealDat 46, LevCh 18, Face 7) | (5) | kept, item (1); the components this section uses (j_X, Θ_μ, e_0, chain-vector data, models, Weil data of R) are now in R08.D1 (g) and P6.S9.R06.D1 (b) |
| rem:P6.S6.R08.ledger | (2) LevCh.Is (20 clauses), Hk3.Core laws, NTypes.e0 (H11), RealAtO (H14/H15 (iii)) | (5) | kept, item (2); the 20 clauses of LevCh.Is are summarised in words |
| rem:P6.S6.R08.ledger | (3) places datum (Places) | (4) | defined: R08.D1 (a) |
| rem:P6.S6.R08.ledger | (3) characters (Chars), incl. the wild clause at p_de, p'_de missing before | (4) | defined: R08.D1 (b) |
| rem:P6.S6.R08.ledger | (3) vertex datum (ranks, signatures, self-dual lattices, orthogonal extension data, stair lattices, core nodes) | (4) | defined: R08.D1 (c) |
| rem:P6.S6.R08.ledger | (3) Cartan involutions, signature frames of a Weil datum | (4) | defined: R08.D1 (d) (W2), (W3) |
| rem:P6.S6.R08.ledger | (3) vacua and coset vectors of a Weil datum | (4) | defined: R08.D1 (d) (W5), (W6) |
| rem:P6.S6.R08.ledger | (3) Weil datum of a pair beyond R10b.D1 (IsWeilDatumO) | (1) | cited res:P6.S3.R01 (Weil data), all clauses present there |
| rem:P6.S6.R08.ledger | (4) frames, sum-frame conditions, adelic frames, levels read in a frame (Frames, IsSumFrame, prodLev) | (4) | defined: R08.D1 (f) |
| rem:P6.S6.R08.ledger | (4) standard datum (Std) | (4) | defined: R08.D1 (f) |
| rem:P6.S6.R08.ledger | (4) normal datum (Normal) and finite data with their vectors | (4) | defined: R08.D1 (f); the conditions on odd vacua (oddE0) stay in Ledger item (3) |
| rem:P6.S6.R08.ledger | (4) local unfolding terms, supports, T_flip, representatives through the stair (unfTerm, unfSupport, Tflip, Reps.through, stair) | (5) | kept, Ledger item (3) (local unfolding model) |
| rem:P6.S6.R08.ledger | (4) chain vector (ChainVec) | (4) | defined: R08.D1 (g) (w, form_X, lift_μ) |
| rem:P6.S6.R08.ledger | (4) real match (RealMatch) | (4) | defined: R08.D1 (g) |
| rem:P6.S6.R08.ledger | (4) sum choice (SumChoice) | (4) | coefficient map defined in R10a.D1 (h); its tie with the family datum stays in Ledger item (1) |
| rem:P6.S6.R08.ledger | (4) class representatives (ClassReps) | (4) | defined: R08.D1 (g) |
| rem:P6.S6.R08.ledger | (4) square constants (IsSquareConst) | (5) | kept, Ledger item (3) |
| rem:P6.S6.R08.ledger | (4) row volume (Vol.IsRow) | (4) | defined: R08.D1 (e) |
| rem:P6.S6.R10a.ledger | flat integrability (FlatIntegrable) | (5) | moved to R08 Ledger item (3) (local unfolding model) |
| rem:P6.S6.R10a.ledger | scalars aa(w) (aaScalar) | (5) | described in R10a (d) through the local unfolding term of aa_w; its value is cited from res:P6.S7.R19.L1; definition in R08 Ledger item (3) |
| rem:P6.S6.R10a.ledger | bare vacua (aaVac) | (4) | defined: R10a.D1 (i) |
| rem:P6.S6.R10a.ledger | coordinate maps colAt_w, rowAt_w | (4) | defined: R10a.D1 (f) |
| rem:P6.S6.R10a.ledger | Fock jet maps (kkMap) | (4) | defined: R10a.D1 (f); jet maps cited from res:P6.S2.R03 |
| rem:P6.S6.R10a.ledger | branching pairing (brPair) | (1) | standard branching map cited from res:P7.S6.R15.L7; the normalised Fock pairing and pairAt written in R10a.D1 (g) |
| rem:P6.S6.R10a.ledger | weight condition (WtOK) | (4) | defined: R10a.D1 (a)-(c) (node parameters, listed weights, weights, jet condition) |
| rem:P6.S6.R10a.ledger | reading condition (ReadOK) | (4) | defined: R10a.D1 (e) |
| rem:P6.S6.R10a.ledger | interlacing, equal shift (Interlace, SameShift) | (4) | defined: R10a.D1 (d) |
| rem:P6.S6.R10a.ledger | volume datum at a tuple (Vol.Is) | (4) | defined: R08.D1 (e) |
| rem:P6.S6.R10a.ledger | flip-finite combinations (IsFlipFin) | (4) | defined: R10a.D1 (i), relative to T_flip |
| rem:P6.S6.R10a.ledger | ψ_C (psiC) | (4) | defined: R10a.D1 (h) |
| rem:P6.S6.R10a.ledger | coefficient map of a sum choice (SumChoice.co) | (4) | defined: R10a.D1 (h) |
| rem:P6.S6.R10a.ledger | maps j_X, Θ_μ of the real datum | (4) | defined as data: R08.D1 (g) |
| rem:P6.S6.R10a.ledger | e_0 of the real datum | (1) | cited res:P6.S9.R06.D1 (b) |
| rem:P6.S6.R10a.ledger | lift_μ of the chain vector | (4) | defined: R08.D1 (g) |

## CHANGED OR ADDED RESULTS

res:P6.S6.R08.D1 -- added: axioms of grid data (places datum, characters, vertex datum with core nodes), of Weil data (W1)-(W6), levels and volume data (at a level, row volume, volume datum at a tuple), grid choices (frames, sum frames, standard datum, finite data and vectors, normal datum without the odd-vacuum conditions, levels read in a frame), chain vectors, real matches, class representatives, the data j_X, Θ_μ, e_0; first Lean root `GlobalTheory.ChiGrid.GridData`.
res:P6.S6.R10a.D1 -- added: node parameters, listed weights and weights, weight condition, interlacing and equal shift, reading condition and reading maps, Fock jet maps and coordinates, column and row maps, standard branching map and branching pairing, pairAt, ψ_C and form_C, the vacua aa_w, flip-finite combinations; first Lean root `GlobalTheory.FunObj.listedWt`.
res:P6.S6.R08 -- changed: (b) and (c) now refer to R08.D1 for the axioms of grid data, Weil data, standard and normal data, chain vectors, real matches, class representatives, row volumes, finite data and levels (the levels levTop and levRow are read in a frame in the sense of R08.D1 (f), which adds the condition GL_n(O) at the places off loc(μ)); no other change.
res:P6.S6.R10a -- changed: (d) names the eleven clauses of SumOK ((flat), (flatA), (fin), (ex), (vec), (indep), (cls), (gam), (wts), (br), (read)) and defines each by reference to R08.D1 and R10a.D1; aa(w) is described; pointers for pairAt, colAt_w, rowAt_w, ψ_C, form_C, j_X; (f): flip-finite and ProjAt point to the new definitions; volume data at μ point to R08.D1 (e). Assertions unchanged.

## STILL OPEN

- rem:P6.S6.R08.ledger; three groups of definitions are not unfolded (no argument is missing in this file):
  (1) realisation data: `Formalism.L2.DIV.FamIn` (17 components), `Formalism.IndefR.Links.RealDat` (46), `LevCh` (18), `Face` (7), and the tie of the sum choice's coefficient map (`GlobalTheory.FunObj.SumChoice.co_is`, through `Formalism.IndefR.Bridge.FamTie`); the namespace `Formalism.IndefR.Links` has about 380 definitions. This gap is shared with rem:P6S5a.ledgerR05 and rem:P6.S4.R03.ledger (ii).
  (2) the laws: `Formalism.IndefR.Links.LevCh.Is` (20 clauses), `GlobalTheory.Hk3.Core` (IsGrp, IsFam, IsModels with 21 clauses, IsChain, IsThP with 7 clauses; LinksChar.lean 122-339), `Formalism.BasicNotions.NTypes.e0`, `Formalism.IndefR.WeilFull.RealAtO`.
  (3) the local unfolding model at a local place (`GlobalTheory.FunObj.{unfTerm, unfSupport, FlatIntegrable, flatTensor, moved, Reps.through, stair, givenLevel, givenDatum, Tflip, aaScalar}`, FlatTensorVacuum.lean 1-300 and ExistsGivenStageEqOne.lean 100-330, built on `GlobalTheory.SplitFlip/SplitWeil/RootEx`, about 210 definitions), the odd vacua of normal data (`Formalism.MainNotions.StandardLatticesGL3.oddE0`, namespace of about 140 definitions), and square constants (`GlobalTheory.FunObj.IsSquareConst`).

## APPENDIX A REQUESTS

None new in this pass. (The two requests of the first pass, vacuum character and theorem of the highest weight, are kept in reviews/closure_pass1/P6_S6_a.closure.md; the label index still has no Appendix A entry for the theorem of the highest weight.)

## REQUESTS TO OTHER FILES

- `P6_S4_a.tex` (paragraph "Real data" before res:P6.S4.R03.L1, Ledger rem:P6.S4.R03.ledger (ii)): define the realisation data in full in one unit (family datum, real datum with its level-character datum and the condition "based at μ_0", face, and the core laws IsGrp/IsFam/IsModels/IsChain/IsThP). Then rem:P6.S6.R08.ledger items (1), (2) and rem:P6S5a.ledgerR05 can cite it. The level-character datum's components (characters agreeing with the character frame, twist characters of finite order, tame, trivial at μ_0 and on A_{E+}^×, ramified exactly at Q_μ and its conjugates, P_g = places above the primes of the character frame, Q_μ twist places, residue conditions, self-dual base frames) are summarised in rem:P6.S6.R08.ledger (2).
- `P6_S7_c.tex` (Setting): "Fin(t, X)" should be the whole condition SumOK of res:P6.S6.R10a (d), whose eleven clauses are now labelled (flat), (flatA), (fin), (ex), (vec), (indep), (cls), (gam), (wts), (br), (read). The description of the local unfolding model in the same Setting (row groups, coset families, staircases, cell weights) is the natural place to complete rem:P6.S6.R08.ledger item (3) as a definition.
- `P6_S7_a.tex` ((N3)): "the vertices of the grid (hermitian spaces V_ij of rank rk_ij with lattices)" can cite res:P6.S6.R08.D1 (c); the places datum of (N3) can cite res:P6.S6.R08.D1 (a), including the depth and the modulus.
- `P6_S9_b.tex` (res:P6.S9.R06.D1 (c)): the coset vectors and the Weil datum vocabulary ("the indicator of κ at the places of the places datum, applied to the vacuum vector") can cite res:P6.S6.R08.D1 (d) (W5), (W6); "row conditions" of volume data can cite res:P6.S6.R08.D1 (e).

## EDITORS' ITEMS

- None new in this pass. The dispositions of the first pass stand (R05.L1 kept, blueprint lean_roots of R10a and notation proposals dismissed as blueprint-only). M10 (theorem of the highest weight not an Appendix A entry): still pending on the Appendix A side; the first pass's request stands.
