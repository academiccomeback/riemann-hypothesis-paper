# Editorial pass ED6_b (2 Dec 2026): P6_S6_a, P6_S6_b, P6_S6_c

Files edited in place: `sections/P6_S6_a.tex` (LF), `sections/P6_S6_b.tex` (CRLF), `sections/P6_S6_c.tex` (LF); line ends kept. Evidence: section "EDITORIAL, 2 DEC 2026" appended to `sections/P6_S6_{a,b,c}.evidence.md`. Builds `P6_S6_a_ed2`, `P6_S6_b_ed2`, `P6_S6_c_ed2`: 0 undefined control sequences, 0 multiply defined labels; every undefined reference is a label defined in another section file (checked by script `build/scratch_ed2_ED6_b/check_refs.py`).

## APPENDIX A CITATIONS

### P6_S6_a

| entry | status | where / reason |
|---|---|---|
| res:A.5.23 | cited | Step 3 of the proof of res:P6.S6.R09, at (VC); "an entry of Appendix A ... is requested" removed; Kudla, Paul kept by name. Hypotheses identical (standard character of sign -1 = (H16); exponents a, b; Fock vacuum for orthonormal frames of eps S and T). |
| res:A.6.19 | cited | (b) in the proof of res:P6.S6.R04 (i) (Borel eigenline) and (ii) (F^kappa = nabla); (b) in res:P6.S6.R06 (b) (contragredient -w_0 mu = mu^vee; index shift noted); (a), (b) in the proof of res:P6.S6.R10.L1 ("an Appendix A entry ... requested" removed). Goodman--Wallach references dropped. res:P6.S6.R10 uses it only through R06 and R10.L1: no citation there. |

### P6_S6_b

| entry | status | where / reason |
|---|---|---|
| res:A.5.17 | cited (a) | Proof of res:P6.S6.R10b.L5 (classical Hermite density). (b) not cited as the statement of L5: L5 uses frames and the span of fock(w,p) over Fock vacua w of level U (Lean ChainFr.FockDense, fockSpan); (b) uses Cartan involutions and "polynomial Fock vectors of level U" (Lean IsFockVec). The entry does not state that such a vector is a sum of fock(w,p) with w of level U, nor how the vacuum condition for frames matches that for Cartan involutions (the orientation question the Appendix writer mentions). |
| res:A.5.19 | cited | Proof of res:P6.S6.R10b.L1, input (a): the bound of L4 is a quantitative form of the entry, L1 its one-variable integrability statement. |
| res:A.5.21 | cited | (a) in the paragraph "Oscillator operators" (exact existential form), Steps 1, 2 of the proof of R10b.L11, Step 2 of the proof of R10b.L14; (b) in the proof of R10b.L9 (b). R10b.L10 uses the operators only through (AR1), (AR2): no citation there. |
| res:A.5.24 | cited | Proof of res:P6.S6.R10b.L6 (b): same matrices, n = n_T, m = n_S, d = partial (canonical commutation relations). |
| res:A.5.31 | cited | (a) in step (3) of the proof of res:P6.S6.R10b.L13 (statement identical: Psi'_g, N_I, kappa, rapidly decreasing cusp forms, W' with the same splitting character for T); the entry also cited in the paragraph "Lifts of listed forms are listed". |

### P6_S6_c

| entry | status | where / reason |
|---|---|---|
| res:A.4.38 | cited (a) | Proof of res:P6.S6.R17.L2 (extension of the isometry between the spans of the columns). |
| res:A.5.17 | cited (c) | (c)(i) of the proof of res:P6.S6.R26.L3. |
| res:A.5.18 | cited (b) | Uniqueness of the vacuum, start of the proof of res:P6.S6.R26.L3. |
| res:A.5.27 | cited | Proof of res:P6.S6.R21.L1 (a), (b); R21 and R22 use it through R21.L1. |
| res:A.5.28 | cited | Proof of res:P6.S6.R21.L2 (a), (b); R21, R22 through R21.L2. |
| res:A.5.29 | cited | Proof of res:P6.S6.R16.L6 and (b) of the proof of res:P6.S6.R26.L2 (both: a continuous function with law (Theta1) orthogonal to every theta function). Not cited at (c)(iii) of the proof of R26.L3: there f is only orthogonal to the Heisenberg translates of one non-zero vacuum (Lean thetaFun_eq_zero_of_orth_heisenbergTranslates); the entry assumes orthogonality to every theta function. |
| res:A.5.30 | cited | Proof of res:P6.S6.R17.L1 ((M1)--(M5), and the scalar of (M3)); (ii) of the proof of res:P6.S6.R17.L5; (ii), (iii) of the proof of res:P6.S6.R18.L1. In R18.L1 (iii) the entry gives the phase of n_C(c) only as "depending on (c,y)"; the text now says that the explicit values e(c_T(r)), H(p_T(r)) at y_B are read from the formalization. |

## REQUESTS

| file | from | request in a few words | status | note |
|---|---|---|---|---|
| P6_S6_a | P6_S4_a p1 | list all axioms of grid, Weil, volume data | already satisfied | res:P6.S6.R08.D1 (a)-(e) |
| P6_S6_a | P6_S6_b p1 | define objects of R10c.Ledger; grids of a real datum (GridPre) | needs a writer | classes, expansions, vectors, v_K, j_X, e_0 now defined (R08.D1, R10a.D1, R10a); matched pairs in (N12) of P6_S7_b; remaining: flat integrability (local unfolding model), theta_down (real datum), GridPre (not defined anywhere). Lean: GlobalTheory.FunObj.FlatIntegrable, RealDat.thDn, GlobalTheory.Grid.GridPre(.Is) |
| P6_S6_a | P6_S7_b p1 | T_flip / local square flip | applied | Ledger (3) points to (N12) preceding res:P6.S7.R13.L1 (checked: Lean FunObj.Tflip = flips of the given stage along flipOrder) |
| P6_S6_a | P6_S7_c p1 | define aa(w) in R10a | applied | R10a (d): aa(w) = c_w d_w p_w (Lean FunObj.aaScalar, aaTerm, aaElt, genAt, bareGrid, SplitFlip.apow) |
| P6_S6_a | P6_S7_c p1 | ordinary-maths local grid model | needs a writer | Ledger item (3); Lean FunObj.unfTerm, unfSupport, flatTensor, moved, Reps.through, stair, givenLevel, givenDatum, on GlobalTheory.SplitFlip/SplitWeil/RootEx (about 210 defs); parts now in P6_S7_b (N12) and P6_S7_c setting |
| P6_S6_a | P6_S7_d p1 | signature axiom; chain-vector identity as axiom | needs a writer | signature: already R08.D1 (c) (V1), (V3), negative index. The identity form(Theta_t y) = e_0 lift_t(y) is not an axiom but the theorem GlobalTheory.RowTest.form_Th (ChainVec.rowForm_Th, from RealDat.chain_Th and ChainVec.thDn_w under RealDat.IsChain); a lemma needs thDn and the chain laws unfolded |
| P6_S6_a | P6_S7_d p1 | unfTerm; place models and vacua of the normal datum; normalised Fock compositions | needs a writer | vacua, vectors, place models: R08.D1 (f); Fock jet maps kk_d: R10a.D1 (f); unfTerm remains (Ledger (3)) |
| P6_S6_a | P6_S7_d p1 | B^br = pairing of tensor product of standard branching maps | already satisfied | R10a.D1 (g) |
| P6_S6_a | P6_S9_b p1 | (H2), (H11), real datum in ordinary maths | needs a writer | (H2), (H11) are in words in R08 (a); the real datum (46 components) remains Ledger (1): Formalism.IndefR.Links.RealDat, LevCh, Face, Formalism.L2.DIV.FamIn |
| P6_S6_a | P6_S9_c p1 | unfold model conditions and core condition of a real datum | needs a writer | Ledger (2) now points to (L_E), (L_Gamma), (L_Theta), (L_X) in the proof of res:P6.S9.R07.L4; Lean GlobalTheory.Hk3.Core, RealDat.IsModels (21 clauses), IsChain, IsGrp, IsFam, IsThP, LevCh.Is |
| P6_S6_a | P13_S5_b p1 | define "W lies over R" in R08 (b) | applied | unfolded inline in the admissibility clause (Lean ChiGrid.GridData.Weil.Over) |
| P6_S6_a | P6_S4_a p2 | axioms incl. coefPlus | already satisfied | R08.D1; coefficient system (W^+, rho^+) defined in R08 (b) |
| P6_S6_a | P6_S6_b p2 | same as P6_S6_b p1 | needs a writer | as above |
| P6_S6_a | P6_S7_b p2 | label_index: R13 labels, R08.D1 | not for this file | label index |
| P6_S6_a | P6_S7_b p2 | cite (N12) definitions; lift_t | applied | Ledger (3) pointers; lift_mu already defined in R08.D1 (g) |
| P6_S6_a | P6_S7_c p2 | local grid model; (N1)-(N4) of standard and normal data | needs a writer | (N1)-(N4) are already axioms of R08.D1 (f) (vac(p) lattice vacuum for the standard lattices, independent of mu at col pairs; st(X)^{-1} carries the lattice; supports off S_N; vector = theta function over vac(p)); local grid model as above |
| P6_S6_a | P6_S7_c p2 | take over levTop, iv_{w,j} | needs a writer | pointer to the P6_S7_c setting added in Ledger (3); takeover needs the local grid (staircase, given levels) |
| P6_S6_a | P6_S7_d p2 | unfTerm, Normal (vac, vec, local functions, place-model clause), edge characters | needs a writer | Normal and finite data in R08.D1 (f); unfTerm and edge characters remain (Ledger (3)) |
| P6_S6_a | P6_S7_d p2 | two systems of frames fr, frC | already satisfied | Lean Std.frC X tau = tau(fr X): the complex frames tau(fr_X) are used in R10a.D1 (f) |
| P6_S6_a | P6_S7_d p2 | pairAt via std branching maps; colMap via normalised Fock compositions | already satisfied | R10a.D1 (f), (g) |
| P6_S6_a | P6_S9_c p2 | print model laws (L_E), (L_Gamma), (L_Theta), (L_X) in real datum | needs a writer | pointer added in Ledger (2) |
| P6_S6_a | P13_S5_b p2 | same as p1 | applied | same edit |
| P6_S6_b | P6_S7_b p1 | cite (N12) matched pairs in R10c (c) and Ledger | applied | statement, proof and Ledger of R10c point to (N12) preceding res:P6.S7.R13.L1; Ledger opening sentence updated |
| P6_S6_b | P6_S7_b p1 | label_index lacks R10b.L4-L9 | not for this file | label index |
| P6_S6_b | P6_S9_c p1 | R10c (d) for every base choice | applied | Lean GlobalTheory.RowEx.LinB, twisted_linear_bound, T.twisted_base_change_lift_exists (IsBase) |
| P6_S6_b | P13_S5_b p1 | R10c (d) for every base choice | applied | same edit |
| P6_S6_b | P6_S9_b p2 | numbered (AR1), (AR2) statement for pairs in the block relation; cite P6.S9.R06.L15 | needs a writer | pointer "paired step with exponents (c_S, c_T) of res:P6.S9.R06.L15" added in Step 1 of L10; the lemma needs Steps 2-3 of L10 restated for arbitrary pairs (Lean PairLift.rulePar_of_pairPar, PairLift.RuleLift.exists_local, LowerMembersRule.pairing_eq_zero). Labels L10, L11, L13, L14 kept |
| P6_S6_b | P6_S9_c p2 | print the bottom clause of the field condition | applied | Lean RowTest.NumbersIn.bottom, BottomIn, SumsIn, IsBottomTri |
| P6_S6_b | P13_S5_b p2 | R10c (d) for every base choice | applied | same edit |
| P6_S6_c | P6_S6_d p1 | R18.L1 into label index; P6_S6_d can point to it | not for this file | label index / P6_S6_d |
| P6_S6_c | P6_S6_d p1 | R19.ledger item (1), FB equivariance | obsolete | res:P6.S6.R19.L2 now states and proves it; no R19 Ledger |
| P6_S6_c | P6_S6_d p1 | R26.ledger law (i) BiAct | obsolete | res:P6.S6.R26.L2 proves it; no R26 Ledger |
| P6_S6_c | P6_S6_d p1 | twist index set written calligraphic T in R25 | obsolete | R25 indexes tuples by s; no calligraphic T in the file |
| P6_S6_c | P6_S7_c p1 | R21 (a) not proved (contr is a theta function) | obsolete | proved in (a) of the proof of res:P6.S6.R21 via R21.L1 (c); no R21 Ledger |
| P6_S6_c | P6_S7_c p1 | local grid model | not for this file | the local unfolding model is named in P6_S6_a (R08 Ledger item (3)), recorded there as needing a writer |
| P6_S6_c | P6_S7_b p2 | R19 Ledger item, FB analogues of R18.L1 | obsolete | res:P6.S6.R19.L2 (Lean flatFB_flagN, jacobiToBesselFlat_intertwines_weilAction, flatSchwartz_targetUnipotent_conj_besselCharacter on its \Lean line) |
| P6_S6_c | P6_S7_c p2 | first statement of R26.L1 open | obsolete | res:P6.S6.R26.L1 proved (assembly of R26.L5-L7) |
| P6_S6_c | P6_S9_b p2 | (1) remark on the variant of R18, R19 without cocompactness; (2) numbered existence of Weil data | needs a writer | (2) applied: res:A.5.26 (a) now cited in the proof of R15 and in R26.L2 (c). (1) needs a writer: Lean GlobalTheory.T.thetaLift_unfolding_integrated_over_family (stated for the general structure Gen), BesL, JacL |

Counts: 38 requests; applied 10; already satisfied or obsolete 11; needs a writer 13; not for this file 4.

## CHANGED RESULTS

- res:P6.S6.R08 -- admissibility clause "W lies over R" unfolded inline (meaning unchanged; Lean ChiGrid.GridData.Weil.Over).
- res:P6.S6.R10a -- (d): the local factor aa(w) of s_AA printed as c_w d_w p_w (Lean FunObj.aaScalar).
- res:P6.S6.R10c -- (d) stated for base choices (Lean RowEx.LinB, twisted_linear_bound); (c) domains of integrability corrected (big kernel on F_{V_{i+1,j+1}}; Lean FunObj.SquareConv, kerBig) and matched pairs pointed to (N12); the field condition, hypothesis of (b), prints the bottom clause (Lean RowTest.NumbersIn.bottom, BottomIn).

## LEFT FOR THE CHIEF EDITOR

1. P6_S7_d.tex (end of the paragraph before the use of `GlobalTheory.RowTest.form_Th`, around line 1073): it calls form(Theta_t y) = e_0 lift_t(y) "an axiom of the chain vector of ch (res:P6.S6.R08 (b))". It is a theorem (RowTest.form_Th = ChainVec.rowForm_Th, from the chain law RealDat.chain_Th and ChainVec.thDn_w), which R08 (b) and R08.D1 (g) do not state. Either P6_S7_d calls it a consequence of the chain law in (H5) (formalized as form_Th), or a writer adds a lemma after R08.D1; (L_Theta) in the proof of res:P6.S9.R07.L4 is the chain law it rests on.
2. P6_S9_b can now cite res:A.5.26 (a) for the existence of Weil data instead of "res:A.5.1 (c), as in the proof of res:P6.S6.R15".
3. P13_S5_b (res:P13.S5.R06.L2, R11.L6) and P6_S9_c (res:P6.S9.R07) can now cite res:P6.S6.R10c (d) directly for base choices instead of "the argument of R10c (d)".
4. "Lies over R" is now printed in three places: P6.S9.R06.D1 (b), R08 (b) (inline) and the paragraph before res:P13.S5.R06.L1 (which says "majorants" for the Cartan involutions). P13_S5_b could cite rather than redefine.
5. res:A.5.17 versus res:P6.S6.R10b.L5: either the entry adds the frames / span-of-fock(w,p) form of dense_coord (with the vacuum convention), or L5 is restated in the Cartan-involution form of (b); only (a) is cited now.
6. res:A.5.29 versus (c)(iii) of the proof of res:P6.S6.R26.L3: the step uses the irreducibility in the form "orthogonal to all Heisenberg translates of one non-zero theta function implies zero" (Lean thetaFun_eq_zero_of_orth_heisenbergTranslates); the entry states only "orthogonal to every theta function". An extra part of the entry would allow a citation there.
7. res:A.5.30 (target part) gives the phase of n_C(c) only abstractly; R18.L1 (iii) uses its value c_T(r) at y_B. The entry could transcribe it.
8. Label index: res:P6.S6.R08.D1, R10a.D1, R10b.L10 to L15, R18.L1 (and the P6_S7_b labels named in its request) must enter label_index.tsv.
9. Not requested, applied: res:P6.S6.R10c (c) said that both kernels are integrable on F_{V_{i,j}}; the big kernel lives on U(V_{i+1,j+1}) (Lean SquareConv). Corrected in the statement and in step (1) of the proof; any file quoting R10c (c) should be checked.
10. Writer items (Lean entry points in the table): the local unfolding model (P6_S6_a Ledger (3)); the realisation data and laws of a real datum (Ledger (1), (2)); a lemma for (AR1), (AR2) along the block relation (P6_S6_b); a remark on the unfolding without cocompactness (P6_S6_c).
