# Closure report: P6_S8_d (closing editor, job P6_S8_c+1, 2026-11-30)

Ledger remarks before: 3 (rem:P6.S8.R09.L1.ledger, rem:P6.S8.R09.L2.ledger, rem:P6.S8.R09.ledger). After: 2 (rem:P6.S8.R09.L2.ledger and rem:P6.S8.R09.ledger, both rewritten; they concern part (b) of res:P6.S8.R09 only). rem:P6.S8.R09.L1.ledger is resolved and removed: a paragraph "Representatives" and Lemmas res:P6.S8.R09.L3, res:P6.S8.R09.L4 were added before res:P6.S8.R09.L1, whose proof now cites them. Part (a) of res:P6.S8.R09 is now proved completely in the paper (modulo the Appendix A inputs named in its statement). Build P6_S8_d_close: OK, 20 pages (17 before), 0 undefined control sequences, 0 multiply defined labels; every undefined reference is a label of another file present in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S8.R09.L1.ledger | fact (i) of the proof of R09.L1: every element of A_theta(M) has exactly one representative in Hom^DS_inf(M) (Lean: GlobalTheory.CuspIntertwiner.existsUnique_intertwiner, 13 dominated declarations; schurMult) | (4) | Lemma res:P6.S8.R09.L3 with proof: cusp forms bounded (A.6.3(b)); the slot-wise Petersson form is continuous on the smooth vectors (closed graph theorem through (F3)) and invariant, hence c times the inner product (Schur's lemma on the irreducible admissible (g,K)-module of K-finite vectors, A.6.2(a), and density); product formula; extension to the Hilbert tensor product; values in L^2_cusp and equivariance by continuity. |
| rem:P6.S8.R09.L1.ledger | fact (ii): a map in Hom^DS_inf(M) with values fixed by an open subgroup represents an element of A_theta(M) (Lean: GlobalTheory.CuspRepr.exists_allMaps, 5 dominated declarations) | (4), with a classical input | Lemma res:P6.S8.R09.L4 with proof: values are smooth vectors (equivariance); Sobolev lemma on the adelic quotient (classical; proved in the archive; Appendix A request 1); verification of (A1)-(A5), (F1)-(F3). |
| rem:P6.S8.R09.L2.ledger | property (H) (Lean: GlobalTheory.GoodProjHypH.hypH_of_goodProj, 128 lines, cone about 1450 declarations) | (5) | Kept; remark rewritten with the route read in the proof body and the exact missing step (passage from the standing conditions to the tame characters, series idempotents and good parameter; final no-fixed-vector implication). |
| rem:P6.S8.R09.L2.ledger | surjectivity of red: K_{B_0} -> GL_{Sigma,r} through level lifts | (5) | Kept; depends on the standing conditions (split, pairwise non-conjugate places of Sigma). |
| rem:P6.S8.R09.L2.ledger | split frames at the places of S and the element y_1 | (5) | Kept; depends on the standing conditions. |
| rem:P6.S8.R09.ledger | (1) part (b) rests on R09.L2 | (5) | Now a pointer to rem:P6.S8.R09.L2.ledger. |
| rem:P6.S8.R09.ledger | (1) R09.L1 rests on two analytic facts taken from Lean statements | (1) | Resolved by res:P6.S8.R09.L3, res:P6.S8.R09.L4 (this file); dropped. |
| rem:P6.S8.R09.ledger | (1) finiteness facts (Fin1), (Fin2) (Lean TrMult.SpecFin, proof not read) | (2) | The printed argument of Step 3 (Harish-Chandra finiteness A.6.2(d), A.6.3) is complete; dropped from the open items, the different Lean route recorded in the remark. |
| rem:P6.S8.R09.ledger | (1) auxiliary split place outside S (Lean exists_splitPlaceHermitianSpace_notMem_finset, not read) | (2) | The printed argument of Step 3 (Chebotarev, A.4.2; duality of the eigen-lattices) is complete; dropped from the open items. |
| rem:P6.S8.R09.ledger | (2) the first Lean root twisted_multiplicity_one needs given_of_top / core_of_weak / characterisation_of_weak | (5) | Kept; given_of_top and core_of_weak read (short reassemblies); the open part is characterisation_of_weak (cone about 750 declarations); recorded that Part XIV applies R09 in this first-root form. |
| rem:P6.S8.R09.ledger | (3) standing conditions (LiftRows.Given) not unfolded; (H2) for the real links (parAt_fst) not reproduced | (5) | Kept; status sentence ("Until these notions are defined in the paper") replaced. |

## CHANGED OR ADDED RESULTS

- res:P6.S8.R09.L3 added: cuspidal M-maps have unique square-integrable equivariant continuous multilinear representatives (assumes rapid decay, A.6.3(b)).
- res:P6.S8.R09.L4 added: a map in Hom^DS_inf(M) whose values are fixed by an open subgroup of U(V)_f represents an element of A_theta(M).
- res:P6.S8.R09 changed (wording of a parenthesis in part (b) only): "(notions of Part XIV, not yet defined here: Remark ...)" replaced by "(components of the indefinite realisation of a point, res:P14.S2.R30ba; the standing conditions are those of Remark rem:P6.S8.R09.standing)". Hypotheses, quantifiers and conclusion unchanged.

## STILL OPEN

- rem:P6.S8.R09.L2.ledger; res:P6.S8.R09.L2 (good representations have type vectors): property (H) for the irreducible level representation fixed by the good projector, the level-lift surjectivity and the split frames; all three depend on the standing conditions of the real links, which are not unfolded in the paper. Lean entry points GlobalTheory.GoodProjHypH.hypH_of_goodProj (128 lines, transitive cone about 1450 declarations), GlobalTheory.T.exists_finiteGroupAction_principalLevelFixedVectors, GlobalTheory.ProjectedLift.liftsExist_rows, GlobalTheory.T.exists_splitFrame_principalLevel_finiteGroup.
- rem:P6.S8.R09.ledger; res:P6.S8.R09 part (b) only: (2) the bridge from the top-level hypotheses of the first Lean root to the standing conditions (GlobalTheory.GivenOfTop.given_of_top, cone about 810 declarations; open part Formalism.IndefR.Links.RealDat3.characterisation_of_weak, cone about 750); (3) the standing conditions themselves (GlobalTheory.LiftRows.Given, cone about 770 declarations: core, params = a parameter choice of 231 lines, types, guard) and the model property (H2) (parAt_fst). Part (a) is complete.

## APPENDIX A REQUESTS

1. **Sobolev lemma on the adelic quotient.** Let E/F be a CM extension, V a non-degenerate hermitian space over E, G = U(V), [G] = G(F)\G(A_F) with a right invariant Haar measure, U an open compact subgroup of G(A_{F,f}), and Phi in L^2([G]) right U-invariant and a smooth vector for the right regular representation of G_infinity. Then Phi has a unique continuous representative psi; psi is C^infinity along G_infinity, its derivatives psi_{X_1...X_l} represent dR(X_1)...dR(X_l)Phi; and there are N and a finite set S of words in the Lie algebra of G_infinity, depending only on U (and G), and C>0 such that |psi(g)| <= C ||g||^N sum_{X in S} ||dR(X)Phi||_{L^2} for all g in G(A_F) (||g|| a height on G(A_F)). Used in res:P6.S8.R09.L4. References: Harish-Chandra, Automorphic Forms on Semisimple Lie Groups (LNM 62), Ch. I; Moeglin-Waldspurger, Spectral Decomposition and Eisenstein Series, Ch. I (citations from memory; primary text to verify). Proved in the archive: GlobalTheory.T.smooth_vector_automorphic_derivatives, GlobalTheory.T.sobolev_bound_for_smooth_vectors, GlobalTheory.T.bounded_automorphic_has_representative.
2. **Density of K-finite vectors in the smooth vectors.** Let (sigma, H) be a continuous unitary representation of U(J_epsilon) (or any real reductive group with maximal compact K). Then the K-finite vectors are dense in the space H^infinity of smooth vectors for its Frechet topology (seminorms ||d sigma(X_1)...d sigma(X_l) w||); consequently the centre of the enveloping algebra acts by scalars on H^infinity when sigma is irreducible. Used in res:P6.S8.R09.L3 (step 2) and res:P6.S8.R09.L4 ((A3)). Reference: Harish-Chandra; Wallach, Real Reductive Groups I, Ch. 1 and Ch. 3; Warner, Harmonic Analysis on Semi-Simple Lie Groups I, Ch. 4 (citations from memory; to verify). Could be added as a clause of A.6.2(a).

## REQUESTS TO OTHER FILES

- P16_S13_a.tex (Appendix D table): add rows for res:P6.S8.R09.L3 (first Lean root GlobalTheory.CuspIntertwiner.existsUnique_intertwiner) and res:P6.S8.R09.L4 (GlobalTheory.CuspRepr.exists_allMaps).
- P14_S2_k.tex, rem:P14.S2.R31d.L2.ledger (and the proof of res:P14.S4.R10ah in P14_S4_d.tex): these apply res:P6.S8.R09 in the form of its first Lean root (top-level hypotheses). The paper proves (a), and (b) only relative to the standing conditions; the bridge given_of_top / characterisation_of_weak is open (rem:P6.S8.R09.ledger (2)). Those remarks should cite rem:P6.S8.R09.ledger (2) so that the dependence is visible.
- P15_S6.tex, res:A.6.2(a): optional clause "K-finite vectors are dense in the smooth vectors (Frechet topology)" (Appendix A request 2).

## EDITORS' ITEMS

- REVIEW RESPONSES F1 ("Editors: a unit for given_of_top (with core_of_weak) is missing from the blueprint"): dismissed here (blueprint-only item); the gap stays recorded in rem:P6.S8.R09.ledger (2), with sizes.
- REVIEW RESPONSES F7 ("Editors: the renaming tau_v -> beta_v is forced by the clash of R01 (tau real places) with R04.D (tau_v type representations)"): dismissed (already applied in (N3) by an explicit dictionary; no further change).
- "Lemmas added and proposed to the editors for numbering": dismissed (numbering is editorial; labels unchanged; R09.L3, R09.L4 added with free labels).
