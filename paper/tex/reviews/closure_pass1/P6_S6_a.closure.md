# Closure report: P6_S6_a (closing editor, job P6_S6_a, 2026-11-30)

Ledger remarks before: 4. After: 2 (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`, rewritten to list only definitional components that remain unfolded). The labels `rem:P6.S6.R09.ledger` and `rem:P6.S6.R10.ledger` are kept on ordinary remarks ("Formal sources of the proof of ..."). Build `P6_S6_a_close`: OK, 32 pages (was 26), 0 undefined control sequences, 0 multiply defined labels, 7 overfull boxes > 10pt (max 40pt, all pre-existing); every `\cref` label is in the file or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R08.ledger | (H1) row size conditions (`LevelPlusSubgroup.SizeRows`) | (1) | cited `res:P6.S9.R06.D1` (a) |
| rem:P6.S6.R08.ledger | (H2) Eisenstein-series tie (`GLq.ESerTie`) | (3) | definition written out (label datum of `res:P8.S7.R01`, type record of P8_S7) |
| rem:P6.S6.R08.ledger | (H3) host hypothesis (`Links.HostHyp`) | (1) | cited `res:P14.S4.R10ac.L2` (HH1)-(HH4) |
| rem:P6.S6.R08.ledger | (H5) core condition (`Hk3.Core`: lev, grp, fam, models, chain, thP) | (5) | named in (H5); kept, Ledger item (2) |
| rem:P6.S6.R08.ledger | (H10) twisted places (`tup_mu_on`, `IsPsi`, `delAt`) | (3) | written out; also (H6)-(H10) CORRECTED: places of the coefficient field LL, not of E |
| rem:P6.S6.R08.ledger | (H11) group record (`grp_record`) | (3) | written at one level (e_0 named, Ledger item (2)) |
| rem:P6.S6.R08.ledger | (H12) first half (`FWT.QHalf`) | (3) | written out |
| rem:P6.S6.R08.ledger | (H14), (H15) full Weil representation (`WeilFull.IsWeilFull`) | (3) | (i), (ii) written out; oscillator formula of (iii) named, Ledger item (2) |
| rem:P6.S6.R08.ledger | (H16) standard of sign -1 (`Theta.IsStdChar`) | (3) | written out |
| rem:P6.S6.R08.ledger | theta kernels `kerA` | (3) | definition printed in (b) |
| rem:P6.S6.R08.ledger | Fock vectors of a Weil datum | (1) | cited the Fock pure tensor of `res:P6.S3.R01` |
| rem:P6.S6.R08.ledger | grid characters, pairs, splitting characters; Weil datum: character, family, Weil data of pairs | (3) | printed in (b) (with (G1) of (N3) of P6_S7_a) |
| rem:P6.S6.R08.ledger | remaining grid / Weil datum axioms (places, vertices, Cartan involutions, frames, vacua, coset vectors) | (5) | Ledger item (3) |
| rem:P6.S6.R08.ledger | volume datum `FunObj.Vol` | (3) | dismissed: pure data, already completely described in (b) |
| rem:P6.S6.R08.ledger | grid choice components and local unfolding terms (`Frames`, `IsSumFrame`, `Std`, `Normal`, `unfTerm`, `unfSupport`, `Tflip`, `Reps.through`, `stair`, `prodLev`) | (5) | Ledger item (4) |
| rem:P6.S6.R08.ledger | real vector `RealVec` | (1) | cited `res:P6.S9.R06.D1` (c) |
| rem:P6.S6.R08.ledger | "lies over" `Over` | (1) | cited `res:P6.S9.R06.D1` (b) |
| rem:P6.S6.R08.ledger | other choice components (`ChainVec`, `RealMatch`, `SumChoice`, `ClassReps`, `IsSquareConst`, `IsRow`) | (5) | Ledger item (4) |
| rem:P6.S6.R08.ledger | family datum, real datum, face as data (`FamIn`, `RealDat`, `LevCh`, `Face`) | (5) | Ledger item (1); shared gap with `rem:P6S5a.ledgerR05`, `rem:P6.S4.R03.ledger` (ii) |
| rem:P6.S6.R09.ledger | Step 2 substitution formula of the Fock model | (2) | cited (Kashiwara-Vergne, Howe, `res:A.5.11`); formal proof pointed to |
| rem:P6.S6.R09.ledger | Step 3 value of the vacuum scalar | (2) | vacuum character (VC) stated, cited (Kudla 1994, Paul 1998), Appendix A request; formal proof pointed to; exponent computation written for both pairs |
| rem:P6.S6.R09.ledger | moved vector is a theta function and Fock vacuum | (3) | sentence + pointer |
| rem:P6.S6.R09.ledger | frame statement for j<m | (3) | sentence + pointer |
| rem:P6.S6.R09.ledger | definiteness of the vertices of the top line and column m | (3) | sentence + pointers |
| rem:P6.S6.R10.ledger | (1) description of the coefficient system (W^+,ρ^+) | (3) | definition printed in R08 (b); pointers in the proof of R10 (a) |
| rem:P6.S6.R10.ledger | (2) R10 (b): coefficient system of X' = W_base | (4) | new lemma `res:P6.S6.R10.L1` with proof; proof of R10 (b) written |
| rem:P6.S6.R10a.ledger | v_K = vSum = vPair | (3) | already printed; nothing remains |
| rem:P6.S6.R10a.ledger | `FlatIntegrable`, `aaScalar`, `kkMap`, `brPair`, `WtOK`, `ReadOK`, `Interlace`, `SameShift`, `Vol.Is`, `IsFlipFin`, `psiC`, coefficient map, j_X, Θ_μ, e_0, lift_μ | (5) | kept in the rewritten Ledger |

(The blueprint-roots note of the old R10a Ledger and the order note of the old R08 Ledger are editorial, blueprint-only; removed from the text, see EDITORS' ITEMS.)

## CHANGED OR ADDED RESULTS

res:P6.S6.R08 -- changed: Hida conditions (H1), (H3) cited; (H2), (H10), (H11), (H12), (H16) and fullness (i), (ii) of (H14)/(H15) written out; (H6)-(H10) corrected to finite places of LL (Lean `RealDat.mu`, `twPl` on `HeightOneSpectrum (𝓞 LL)`); (b) adds grid characters, the pairs of the arrows, splitting characters, the Weil datum's standard character and Weil data of pairs, Fock vectors, theta kernels, the definition of (W^+,ρ^+), real vectors, and the set PA via exponents of 𝔞_E = 𝔠_K O_E 𝔟^{-1}.
res:P6.S6.R10.L1 -- added: an admissible coefficient system in non-zero invariant duality with an all-plus model of a definite space is W_Φ(N,(Λ^∨_τ)) (Λ_τ = λ_τ - ρ_c); first Lean root `GlobalTheory.CoefBase.core`.
res:P6.S6.R10 -- changed: in (b) the hypothesis "given by the models of R" made explicit (θ_R infinite family; (W_X,ρ_X), pr_X satisfy the hypotheses of R10.L1), "lies over" cited; conclusion unchanged.

## STILL OPEN

- rem:P6.S6.R08.ledger; definitions not unfolded (no argument missing in this file): (1) family datum, real datum, face as data; (2) core condition (H5) (level-character datum based at μ_0 and the five groups of laws), the idempotent e_0 in (H11), the oscillator formula in (H14)/(H15); (3) remaining grid and Weil datum axioms; (4) components of grid choices, local unfolding terms and choices. Lean entry points: `GlobalTheory.RowClaim.HidaSetting` (18 fields), `GlobalTheory.Hk3.Core` (6 groups; `RealDat.IsModels` 21 clauses, `IsThP` 7, `LevCh.Is` 20; LinksChar.lean 122-339), `Formalism.L2.DIV.FamIn` (17), `Formalism.IndefR.Links.RealDat` (46) / `LevCh` (18) / `Face` (7), `GlobalTheory.ChiGrid.{Places, Vertices, GridData.Weil}` (Weil 14 fields), `Formalism.IndefR.WeilFull.RealAtO`, `Formalism.BasicNotions.NTypes.e0`, `GlobalTheory.RowTest.Choice` (13 fields), `GlobalTheory.FunObj.GridChoice` (10 fields) with `Std`, `Normal` (KernelNormConstantSpec.lean 203-283) and InvVolConjLevelOne.lean 185-330. Size: definitions of roughly 300 lines.
- rem:P6.S6.R10a.ledger; definitions not unfolded: flat integrability, aa-scalars, coordinate maps and branching pairing, weight/reading/interlacing/equal-shift conditions of SumOK, `Vol.Is`, `IsFlipFin`, `psiC`, coefficient map of a sum choice, maps j_X, Θ_μ, e_0, lift_μ. Lean entry points: `GlobalTheory.FunObj.GridChoice.SumOK` (11 clauses), InvVolConjLevelOne.lean 185-409, StepUnfold.lean. Size: about 250 lines of definitions.

## APPENDIX A REQUESTS

1. (Vacuum character of a definite Weil datum; to join A.5.1 or A.5.11.) Let E/F be a CM extension, ψ a non-trivial continuous character of A_F/F with ψ_∞(x) = exp(-2πi Σ_τ θ_τ(x⊗1)) (standard of sign -1), (S,T) non-degenerate hermitian spaces over E with T totally positive definite and S totally definite of sign ε ∈ {±1}, ω a Weil representation of U(S)(A_F) × U(T)(A_F) on the lattice model (a Weil datum in the sense of A.5.1 (c)) with splitting characters χ_S, χ_T (Hecke characters with χ_S|A_F^× = η_{E/F}^{rk S}, χ_T|A_F^× = η_{E/F}^{rk T}, as in the formalization's notion of a Weil datum) having archimedean exponents a(τ), b(τ) at τ (χ(y) = (θ_τ(y)/|θ_τ(y)|)^{2a(τ)} for τ-pure archimedean ideles y). Let f be a theta function which at every real place τ is annihilated by the annihilation operators of the Fock model attached to orthonormal frames of εS and T. Then for compact real points x of U(S) and y of U(T), ω(x,y)f = ∏_τ det(x_τ)^{-(b(τ)+ε rk T/2)} det(y_τ)^{a(τ)+ε rk S/2} f. References: S. Kudla, Splitting metaplectic covers of dual reductive pairs, Israel J. Math. 87 (1994) (the splitting by χ_S, χ_T and its restriction to maximal compact subgroups); A. Paul, Howe correspondence for real unitary groups, J. Funct. Anal. 159 (1998) (the Fock model and the action of the maximal compact subgroup on the constant polynomial); M. Kashiwara and M. Vergne, On the Segal-Shale-Weil representations and harmonic polynomials, Invent. Math. 44 (1978). The formalization proves it (`GlobalTheory.WeilVacChar.vacuum_character`). Used in Step 3 of the proof of res:P6.S6.R09.
2. (Theorem of the highest weight for GL_N(C) and U(N), and the contragredient; referee item M10.) For every dominant μ ∈ Z^N there is, up to isomorphism, exactly one irreducible rational representation of GL_N(C) (equivalently, irreducible continuous representation of U(N)) of highest weight μ for the diagonal torus and the upper triangular Borel subgroup; its Borel eigenvectors form one line; two such representations are isomorphic if and only if their highest weights agree; and the contragredient of the one of highest weight μ has highest weight -w_0μ = μ^∨ = (-μ_{N-1},…,-μ_0). Reference: R. Goodman and N. R. Wallach, Symmetry, Representations, and Invariants, Springer GTM 255 (2009), Chapter 3 (highest-weight theory). Used in res:P6.S6.R04 (i), res:P6.S6.R06 (b) and res:P6.S6.R10.L1.

## REQUESTS TO OTHER FILES

- `P13_S5_c.tex` (its text paraphrases (H6)-(H10) as "the five conditions of the character tuples of the point"): (H6)-(H10) of res:P6.S6.R08 now range over the finite places of the coefficient field LL (Lean `RealDat.twPl`, `RealDat.mu`); any sentence there or in `P14_S4_e.tex` that speaks of places of E for these tuples should be aligned.
- `P6_S9_b.tex` (`res:P6.S9.R06.D1`): it refers to "the Eisenstein-series tie (H2) and the group record (H11) ... of res:P6.S6.R08 (a)"; these are now written out there; no change needed, but its remark `res:P6.S9.R06.D1.rem` may drop any statement that they are undefined.
- Whoever defines the indefinite realisation data (family datum, real datum and its laws, face) for `rem:P6S5a.ledgerR05` and `rem:P6.S4.R03.ledger` (ii) should also close items (1)-(2) of `rem:P6.S6.R08.ledger`.

## EDITORS' ITEMS

- APPLIED (evidence F4/order note): grid choices, coset families, local unfolding terms and levels stay in res:P6.S6.R08 (b); the sentence about the blueprint order is removed from the printed text (blueprint-only).
- APPLIED (M8): the host ideal 𝔞_E is identified with 𝔞 = 𝔠_K O_E 𝔟^{-1} of the conventions preceding res:P6.S4.R02.L1.
- APPLIED (M10): Appendix A request 2 (theorem of the highest weight, contragredient); the printed citations in R04 (i), R06 (b) are unchanged; the new lemma cites Goodman-Wallach by chapter only.
- DISMISSED (blueprint-only): correction of the lean_roots of R10a (`ArchTens.FlipAt`, `InfiniteCoordinateUnfold.UnfoldAt` are false resolutions; the unit uses `RowClaim.{FlipAt, UnfoldAt}`); blueprint deps/order R08 -> grid choice; notation proposals (N^R_j, N^C_i, entries in bold, \mathsf g_C), already in use.
- DISMISSED: "keep R05.L1 or move R06 before R05": R05.L1 is kept before R05, no order defect remains in the file.
- DISMISSED: harmonisation of "twist t / index a" with P6_S6_b: P6_S6_b's vocabulary uses twists μ (res:P6.S6.R10b.D1); no change in this file.
