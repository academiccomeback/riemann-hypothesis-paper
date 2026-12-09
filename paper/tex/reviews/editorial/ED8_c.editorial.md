# Editorial pass ED8_c (2 Dec 2026): P8_S7

File changed: `sections/P8_S7.tex`, edited in place with CRLF line ends kept. An "EDITORIAL, 2 DEC 2026" section was appended to `sections/P8_S7.evidence.md`. Build `P8_S7_ed2`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt. There are 26 distinct undefined references; each is to a label defined in another section file, including `res:A.7.13` and `res:A.7.14` in P15_S7.tex.

## APPENDIX A CITATIONS

### P8_S7

- **res:A.7.14** (finite-field derivatives: mirabolic expansion, heredity, Gelfand--Graev norm): **cited**, all in proofs.
  - `res:P8.S7.R02.L4`, proof, Step 3 (line 108): "the mirabolic expansion of \cref{res:A.7.14}~(a) with $\mathsf l=k$".
    - The hypotheses fit. The entry needs F(pxp^{-1}) = F(x) only for p, x in M_{l+1}, which is weaker than the text's invariance under conjugation by M_{k+1}. The range l = k >= 1 is covered.
    - The notation is the same as in the paragraph before L3: wh, res_i, der_i, Gamma_n with Gamma_0 = 1, and HC_{a,b}. For a = 0 or b = 0 the entry spells out HC as alpha(1)beta, resp. beta(1)alpha. This is how the text's "parabolic of type (a,b)" reads in that case.
    - The entry also states that der_i F is a class function for 0 <= i <= l, which the text uses.
    - The Bernstein--Zelevinsky, S. I. Gelfand and Zelevinsky references were dropped, since the entry carries them. The theorem's name and the one-sentence description of the filtration stay.
  - `res:P8.S7.R02.L4`, proof, Step 4 (line 110):
    - Heredity is cited as \cref{res:A.7.14}~(b). It is stated for class functions, as in the text. The "loc. cit." references were dropped.
    - wh_n(Gamma_n) = <Gamma_n,Gamma_n> = g^n - g^{n-1} for n >= 1 is cited as \cref{res:A.7.14}~(c). The Steinberg reference was dropped. The double-coset sketch stays.
  - `res:P8.S7.R02.L2`, proof (line 137). The brief does not name this place, but it is a real use. "The Whittaker multiplicity of a Harish-Chandra product is the product of the multiplicities" is now "(heredity, \cref{res:A.7.14}~(b), applied one factor at a time by the transitivity of Harish-Chandra induction, \cref{res:A.7.13}~(b))". This replaces "Zelevinsky, loc. cit., §13".
    - The Lean check agrees. `GlobalTheory.GLq.Leibniz.wh_hcL` proves wh(hcL L) = 1 by induction on the list, using `GlobalTheory.GLq.WhMul.wh_hcT` (heredity) and `hcL_cons`.
- **res:A.7.13** (Harish-Chandra induction for GL_n(F_g)): **cited** in the proof of `res:P8.S7.R02` at two steps, and in L2 as above.
  - Step 2 (line 151): "the Mackey formula for cuspidal data, \cref{res:A.7.13}~(d)".
    - This replaces the Howlett--Lehrer and Digne--Michel parenthetical.
    - Part (d) gives the three facts used: permutation invariance; no common constituent unless the lists agree up to order; irreducibility for pairwise non-isomorphic data. Together they show that chi_f is irreducible and is the only character of label f.
    - "Every irreducible character has exactly one label" is now cited as \cref{res:A.7.13}~(e), for the bijections q -> tau_q of `res:P8.S7.R01`. After Step 0, labels are Green's labels, and R01 (ii), (iii) make Green's map a bijection, as (e) requires.
    - **One normalisation difference was bridged in the text.** The paper's definition of "has label" before R02, like the Lean `HasLabelO` / `hcRep K b lam`, allows a partition of {1,...,r} into arbitrary blocks. A.7.13 uses compositions, that is, consecutive blocks. A clause now says that the blocks may be taken consecutive, because conjugation by a permutation matrix does not change the induced character. It cites `GlobalTheory.T.exists_monotone_blocks_same_harishChandra_character` (sig read). That lemma is used in the Lean exactly for the squarefree-label identification (`isCuspProdChar_of_squarefree`).
  - Step 0 (line 143): the uniqueness of the label, "the disjointness of Harish-Chandra series cited in Step 2", now carries \cref{res:A.7.13}~(e). The entry derives (e) for g >= 5, which matches the sentence's existing "uses g >= 5".
  - **Not cited at the geometric lemma** in the proof of `res:P8.S7.R02.L2` (line 137).
    - The text uses the filtration of the Jacquet module of a Harish-Chandra product of cuspidals along the parabolic of type (i, r-i). Its subquotients are indexed by the subsets I. This is the Harish-Chandra restriction of an induction, Lean `GlobalTheory.GLq.ResCuspProd.main`.
    - A.7.13 states adjunction, transitivity, cuspidal support, the inner product <R(tau),R(tau')> of two cuspidal inductions, and series. It does not state the restriction of an induction (the geometric lemma / Mackey formula for *R_M R_L).
    - The existing citation stays: `res:A.7.1` in the p-adic form, "the finite-field form being identical", and Zelevinsky LNM 869 §§9--10.
  - The definitions of labels and series idempotents before R02 (line 40) are opened as a place of use in the P15_S7 evidence, but they were **not changed**. The properties of the e_g(f) that the file uses later (central, idempotent, orthogonal, summing to [1]) are part of the type record (line 42), not consequences drawn in this file. No citation is needed there.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P8_S7 | (none) | list B of the brief is empty | - | no requests addressed to this file |

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

- **Geometric lemma over F_g.** The proof of `res:P8.S7.R02.L2` still cites the geometric lemma for finite fields through the p-adic `res:A.7.1` ("the finite-field form being identical") and Zelevinsky LNM 869. If an exact citation is wanted, Appendix A would need a finite-field geometric-lemma entry. The form used is: the Harish-Chandra restriction to GL_i x GL_{r-i} of R(tau_1,...,tau_s), with the tau_c cuspidal, is the sum over subsets I with sum_{c in I} d_c = i of R(tau_c : c in I) ⊗ R(tau_c : c not in I). Lean: `GlobalTheory.GLq.ResCuspProd.main`. A.7.13 could take it as a new part.
- **Layout.** The Step 3 paragraph of the proof of R02.L4 is wrapped in `{\sloppy ... \par}`. Dropping the bibliography had left two overfull lines (72pt, 29pt) at its three Lean pointers. The file already uses this device in seven other paragraphs.
