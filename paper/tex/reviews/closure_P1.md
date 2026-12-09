# Closure of Part I (with Appendix A.1) for the joint PDF with Part 0

Closing edit of 2026-11-26 for the PDF that contains Part 0, Part I and Appendix A.1 (179 pages in the joint test build). Files edited:
`sections/P1_S1.tex`, `P1_S2.tex`, `P1_S3.tex`, `P1_S4.tex`, `P1_S5.tex`, `P15_S1.tex` and their evidence files (section "CLOSING EDIT (Part I, 2026-11-26)"
appended to each). Nothing else was changed: the three files of Part 0 and `front_part0.tex` were not edited (time stamps of 2026-11-23), and
what they have to change is listed in section 2. Copies of the twelve files as they were before this edit are in
`build/scratch_closure_P1/before/`; the replacements are logged in `build/scratch_closure_P1/edits.log`; the scripts are in `build/scratch_closure_P1/scripts/`.

How an item was checked: **Lean** = the Lean source was read in this pass (declarations named); **Part N** = compared with the written text of that
Part in `tex/sections`; **web report** = taken from `citations_P1.md` or `mathlib_P1.md` (public pages read by another agent; no network in this pass);
**local** = a file of the project was read, searched or built. What was done: confirmed (the sentence stays), corrected (the sentence or symbol was
wrong or clashed and is replaced), rewritten (the text now asserts only what is established and says what was not checked), applied, dismissed (with
the reason), blueprint-only (the text is right; the design files need the change), Part 0 (nothing to change in Part I; see section 2).

The PDF itself was not looked at: this machine has no PDF renderer. The build logs, the `.aux` file and the generated bodies of the joint build were read instead.

## 1. Items

### A. "NOT CHECKED" sections and notes for the editors of the four audits

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| A1 | audit a, sec. 3 | 26 library (Mathlib) declarations behind P1.S1 and P1.S2, not checked against a source | Confirmed against the public documentation: all agree with the sentences that rest on them, except the name of the constant of the functional equation (C1). The text now says what was read and what was not ("How to read Part I") | web report (`mathlib_P1.md`, table and sec. 3) |
| A2 | audit a, sec. 4 (1) | S_rho (residue weight) against the ramp sum S_chi | Dismissed: no statement or display contains both; rho is never a character in Part 0, Part I or A.1; Part 0 is published with S_rho | local (audit; search) |
| A3 | audit a, sec. 4 (2) | Growth constant C / C_0 / C_g and variable u / v of pole data | Confirmed: P1.S3 writes C_g (37 places, no C_0 left) and the variable v, as P1.S2; Part 0 writes C_g and u, a bound variable (see D10) | local (search) |
| A4 | audit a, sec. 5.1 | "w_xi = 1 if xi^* is present and xi = xi^*": one letter, two readings | Dismissed: the statement says "The star is part of the name of this element"; the name is used in P1.S3 and P1.S5 | local |
| A5 | audit a, sec. 5.2 | c_0 (parameter of P1.S2.R08, point of C in P1.S3) and c_rho | Dismissed: local uses, never in one statement | local |
| A6 | audit a, sec. 5.3 | Imaginary unit printed i in the proof of P1.S1.R05 and upright in P1.S3 | Corrected: upright in P1.S1.R05 | local |
| A7 | audit a, sec. 5.4 | `GlobalTheory.HkLocal.logDeriv_local` among the roots of P1.S2.R13 | Blueprint-only | audit a |
| A8 | audit a, appendix entries | P1.S2.R01 (3) cites A.1.2 for "entire" and for L(1, chi) != 0 | Corrected: "entire (P1.S1.R02 (3)) and L(1, chi) != 0 (A.1.2)" | local |
| A9 | audit a, appendix entries | Facts used in P1.S2 without an appendix entry (Laurent constant of zeta; five theorems of Rudin) | Applied: A.1.1 (g) and A.1.6 are cited at every place (B1) | local |
| A10 | audit b, sec. 6 | 13 library statements named in the proof bodies of P1.S3, and further names | Confirmed against the documentation; no printed step rests on them | web report |
| A11 | audit b, sec. 6 | Rudin, Theorem 7.26, and Ahlfors, Ch. 4, 2.3, could not be opened | Ahlfors: confirmed (contents of the 3rd edition). Rudin: number not confirmed; uniform form of B2 | web report (rows 21, 23, 26) |
| A12 | audit b, sec. 6 | `level_gm_le_on_family_scales` (body) and `EAt`, `FamCore`, `FamP`, `ChainTied` behind the formal hypothesis of `level_of_tiedWin` | Dismissed for Part I: P1.S3.R17 is stated for an abstract window set, and these declarations are the subject of P14.S7.R04. Not unfolded; line 5 of section 4 | Lean: `Formalism.HC.level_of_tiedWin`, `Formalism.HC.exists_small_eps` (statements) |
| A13 | audit b, sec. 6 | `PChar.of`, `PChar.inv`, `PChar.one`, `An.gChi`, `Gz`, `gChi_eq`, `Gz_eq` (the bridge from the formal detector to the printed one) | Confirmed: audit a read them in full for P1.S2.R01 to R03 | local (audit a, sec. 2 and 3) |
| A14 | audit b, sec. 6 | Comparison of P1.S3.R13 with Turan, Knapowski and Turan, Pintz | Rewritten, see B3 | web report |
| A15 | audit b, sec. 7 | First root of P1.S3.R17 should be `level_of_tiedWin` | Applied in the text: the Lean line now begins with it, and the remark after R17 says "first declaration" / "second declaration" accordingly. Blueprint-only for the design file | Lean: both statements |
| A16 | audit b, sec. 7 and 3.6 | The symbol G_K has two meanings in the joint PDF | Corrected, see D15 | Part 0 |
| A17 | audit b, sec. 7 | P1.S3.R14 (a), (b), R15 (b) keep "for every real Y_0 there is a real Y >= Y_0 with Y > 0" | Dismissed: hypotheses of window type, equivalent to the Lean form, used in this form by the proofs | audit b |
| A18 | audit b, sec. 7 | In P1.S3.R11 the letter M is defined in (a) and existential in (b) | Dismissed: each part binds it; M is among the local letters of Section 3 named at the beginning of Part I | local |
| A19 | audit b, sec. 7 | Opening of Section 3 describes P1.S3.R04 with another kernel | Corrected: the kernel and the bound of R04 | local (statement of R04) |
| A20 | audits b and d, notes | The evidence files of P1.S3 and P1.S5 describe superseded text (C_0, old definition in R16, old place of R08, old clause (f) of R09) | Applied: the new sections of the evidence files list the stale items | local |
| A21 | audit c, NOT CHECKED | 18 library statements behind P1.S4 | Confirmed against the documentation | web report |
| A22 | audit c, NOT CHECKED | That the library's Euler constant is the limit of sum 1/s - log M (inferred) | Confirmed; P1.S4.R09, Step 1, now identifies the constant with that of A.1.1 (g) | web report (note 3.6) |
| A23 | audit c, NOT CHECKED (E7) | `Deduction.ch_top` and the positivity of a_t, w_{u,j} where later Parts use the gap | Dismissed for Part I: in Part I the gap is used only at classes of A_0, where positivity is a hypothesis (audits c, d). Not unfolded; line 5 of section 4 | Lean: `Deduction.ch_top` (signature only) |
| A24 | audit c, NOT CHECKED | Part 0's conditions (H), (Z) and Theorem B against P1.S5; "inert in K" against the inert primes of a host datum | Applied: paragraph "Comparison with the Introduction" after P1.S5.R15; new paragraph on the inert primes in `rem:P1.S5.chid` (D17, D20 to D29) | Part 0; Lean: `Formalism.HC.EAtH` |
| A25 | audit d, sec. 5 | Library statements behind P1.S5 (conductors, Jacobi symbol) | Confirmed against the documentation; the text proves (I1) to (I4) itself and cites A.1.7 | web report |
| A26 | audit d, sec. 5 and 3.7 | Theorem numbers in Serre's book | Rewritten: uniform form of B2 | web report (rows 28, 29) |
| A27 | audit d, sec. 5 | The PDF was not looked at | Still so: no renderer. Line 4 of section 4 | local (logs, .aux, generated bodies) |
| A28 | audit d, sec. 5 | Results of other sections that Section 5 cites were not re-audited by audit d | Dismissed: they are the results audited by audits a and c | local |
| A29 | audit d, sec. 6 | Lean line of P1.S5.R15 begins with `gmA_eq`; `Lnk.char_at` on the Lean line of P1.S5.R12 belongs to P14.S6.R04 | Applied: R15 now begins with `core_gm`, then `ch_core`, `hostFactsS`, `charsA`, `gmA_eq`, `sigA_le`; the name is removed from R12 | Lean: `UpperTheory.Comparison₂.core_gm` (statement), `Formalism.MainNotions.Lnk.char_at`, `Lnk.Char_at` |
| A30 | audit d, sec. 6 | The closing paragraph of P1.S5.R09 cites P2.S1.R03, R05, R06; the remark cites P0.S2.R04b | Confirmed: P2.S1.R05 (a) is (D1) and P2.S1.R06 (i) is (D2); in the joint build the three references print as words | Part II (`P2_S1_a.tex`), local |
| A31 | audit d, sec. 6 | Blueprint: first root of P1.S5.R15; sketch of P1.S5.R02 says "host datum" where the text has an arbitrary datum | Blueprint-only | audit d |

### B. Citations and the appendix (`citations_P1.md`, `appendix_P1.md`)

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| B1 | appendix report, sec. 2 | 28 places in Part I that should cite an appendix entry | Applied, all 28: 20 references to A.1.6, 9 to A.1.7 and 2 to A.1.1 (g) now stand in Part I, each with its part. Items 14, 26 and 27 were applied in rewritten sentences (order of vanishing through A.1.6 (h); the remark through A.1.7 (f)) | local (search; joint build: no unresolved reference) |
| B2 | task 1; citations rows 15 to 21, 26, 28, 29 | Ten citations with theorem numbers that could not be confirmed (Rudin 1.38, 10.28, 10.20, 10.18, 7.26 twice; Titchmarsh 2.1; Montgomery and Vaughan, Corollary 1.16; Serre, Theorems 5 and 6), and four more numbers added in A.1.6 from memory (Rudin 1.26, 1.34; Principles 5.10, 2.41) | Rewritten in one form everywhere. Part I cites the appendix entry only; no theorem number of these books is printed in Part I. In the appendix each reference gives the chapter, then the number, and the proofs of A.1.1 (g), A.1.6 and A.1.7 say "as we recall the numbering"; the new paragraph "Sources" at the head of A.1 names the editions and says that these numbers were not compared with the printed works | web report; local |
| B3 | citations, task 3 | "we know no reference for the form above" (`rem:P1S3-landau`); the same in `rem:A15-compare` | Rewritten: P1.S3.R13 is called a windowed form of Landau's theorem; the remark names what was found (Knapowski and Turan 1962 through the survey of Martin and Scarfy, arXiv:1202.3408; effective forms attributed to Pintz by Johnston and Trudgian, arXiv:2511.09978; Kaczorowski and Pintz 1986/87), says that these works were not read, that R13 was not compared with them in detail, and that no claim of priority is made. `rem:A15-compare` points to that remark | web report |
| B4 | citations, correction 2; appendix finding 3 | Spelling of Titchmarsh's title; a checkable reference for the Laurent constant | Applied: the reference left Part I (it cites A.1.1 (g)); the proof of A.1.1 (g) gives DLMF (25.2.4), (25.2.5) first | web report (row 19) |
| B5 | citations, correction 3 | Editions not named | Applied: paragraph "Sources" of A.1. Confirmed there: chapters and sections of Davenport, Montgomery and Vaughan, Titchmarsh, Whittaker and Watson, Ahlfors; Apostol through a secondary source. The bibliographic data of the books of Apostol, Rudin and Serre are said to be given as recalled | web report |
| B6 | citations, correction 4 | "Montgomery and Vaughan, Chapter 10"; "Apostol, Chapter 12" | Applied for the first (now "Section 10.1", confirmed). Apostol stays at chapter level (the section title was seen in a secondary source only) | web report (rows 6, 13) |
| B7 | citations rows 1 to 14, 23, 24, 27 | 17 citations verified | Confirmed; the sentences stay | web report |
| B8 | citations, task 4, items 1 to 16 | Classical facts used with no citation | Applied for 13 (identity theorem, dominated and monotone convergence, removable singularities, Taylor's formula for the exponential, Heine-Borel, mean value theorem: A.1.6). Left as named elementary facts: equality of meromorphic functions (the sentence gives the reason), Lagrange's theorem, the Chinese remainder theorem | local |
| B9 | citations, task 4, item 17 | Multiplicativity of the Legendre symbol; it is a non-principal character | Applied: A.1.7 (a) in step (c) of the proof of P1.S5.R10 and in the remark | local |
| B10 | citations, task 4, item 18; appendix finding 2 | "the Legendre symbol modulo d is the quadratic character of Q(sqrt(-d))" without proof; Kronecker symbol at 2 not defined | Applied: A.1.7 now defines the Kronecker symbol at 2 and has a new part (f) (for a prime d = 7 mod 8, (-d/p) = (p/d) for every prime p != d), proved from (c) and (e); the remark cites it | local (proof of (f)) |
| B11 | appendix finding 1 | Position of A.1.6 and A.1.7 | Confirmed: they stay after the remark, so that A.1.1 to A.1.5 and the remark keep the places 1 to 6 of the section. See line 9 of section 4 for the first digit | local (`.aux` of the published build and of the joint build) |
| B12 | appendix finding 6 | The index tool reports no user of `LHost.jac_two_d` | Dismissed: a property of the index, not of the text | local |
| B13 | appendix finding 7 | Standard facts used without a name and without an entry | Rewritten for the power series expansion (P1.S2 conventions, P1.S3 notation: the expansion is no longer used). Left: products and regrouping of absolutely convergent series, the fundamental theorem of calculus, the exponential series (line 7 of section 4) | local |
| B14 | appendix report, sec. 3 | Lines for A.1.6, A.1.7 in the design files | Blueprint-only; the lines proposed there now lack part (f) of A.1.7 | local |
| B15 | citations, side effects | Files cached by the fetch tool in a `.claude` folder and in the scratchpad | Dismissed: not touched (rule); for the user's decision | none |

### C. Library statements (`mathlib_P1.md`, sec. 4 and 5)

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| C1 | sec. 4, item 1 (required) | P1.S1.R06 (b) calls rn(phi) "the root number of phi" | Corrected: a constant of absolute value 1, in the usual terminology the root number of the conjugate character, obtained in the formalization as the library's root number of phi^{-1}. The proof uses only that it exists | web report (row 10) |
| C2 | sec. 4, item 2 | `primorial_le_4_pow` is not in the present documentation | Applied: note in the Lean line of A.1.4 | web report (row 19) |
| C3 | sec. 4, item 3; appendix finding 5 | Library names on the Lean line of A.1.6 without namespace | Applied: full names; note on the alias | web report |
| C4 | sec. 4, item 4 (optional) | Lean line of P1.S1.R05 does not list the library inputs of `Claim.zeta` | Dismissed: the line names the inputs of the printed route; Lean lines are kept unless the change is the point | none |
| C5 | sec. 5 | The library at the pinned commit; the export of `isCompact_closedBall`; verbatim wording | Rewritten: Part I says that the documentation of November 2026 was read and the pinned version was not. Line 1 of section 4 | web report |

### D. Part 0 against Part I

Every disagreement found by the four audits and in this pass. "Part 0 (R0-n)" refers to section 2.

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| D1 | audit a, 1 | Numbering of the five end results in P1.S1 differs from P0.S1.R02 | Corrected in Part I: HP is the Main Theorem, RH, GRH, GRH_prim are (i), (ii), (iii) of the corollary; then the numbering (i) to (v) of P14.S8.R03a | Part 0; Part XIV (`P14_S8.tex`) |
| D2 | audit a, 2 | RH with "s != 1" (Part I, Lean) or without (Part 0) | Confirmed: Part I keeps the formal hypothesis; one sentence says why Part 0 may omit it | Part 0; audit a (Lean) |
| D3 | audit a, 3 | P0.S2.R01 (3) calls the statement for primitive characters "the Main Theorem" | Part 0 (R0-7): the statement is HP_prim; the passage is P1.S1.R04 (b) | Part 0; audit a (Lean: `ZeroFreeAll`, `EveryCharacter`) |
| D4 | audit a, 4 and 5 | Pole of L at 1 asserted or not; reading convention against explicit hypotheses | Dismissed: consistent | Part 0 |
| D5 | audit a, 6 | g_chi for primitive characters (Part 0) or for all characters of a family (Part I) | Dismissed: Part I is the general form and is the formal one; Part 0 speaks of the application | audit a (Lean) |
| D6 | audit a, 7 | "Cyclic level": the set (Part 0) or the triple (Part I) | Applied in Part I: P1.S2.R02 (4) says that the set is also called so | Part 0 |
| D7 | audit a, 8 (a) | Summation index n (Part 0) or l (Part I, A.1) | Dismissed: bound letters; the table of Part 0 lists this use of n | Part 0 |
| D8 | audit a, 8 (b) and 9 | Proof of P0.S1.R02: parity e, completed function Lambda(s, chi), constant w(chi-bar); Part I and A.1.1: kappa_chi, L-hat, rn | Part 0 (R0-8, recommended): Lambda is also the von Mangoldt function and the kernel of Lambda_psi in the same document. Part I now says that Part 0 carries out the same deduction | Part 0 |
| D9 | audit a, 8 (d) | "closed under inversion" against "xi-bar in K" | Dismissed: the same (conventions of P1.S2) | local |
| D10 | audit a, 8 (c); audit b, 3.3 | Quotation of P1.S3.R13 in Part 0: "measurable", variable u; Part I: "Borel measurable", variable v | Part 0 (R0-6) for "Borel measurable" (the formal hypothesis). The letter of integration is a bound letter: dismissed | audit b (Lean: `PoleData`) |
| D11 | audit a, 10 | References of Part I to results outside the PDF | Confirmed: seven labels, ten places, all print as words (section 5) | local |
| D12 | audit b, 3.1, 3.2, 3.4, 3.5 | lambda-windows, Theorem A, the eps-scheme, A.1.5 | Confirmed: no disagreement (the definition has the wording of Part 0 since audit b) | audit b |
| D13 | audit b, 3.6 | G_K: list of growth constants in Part 0 (P0.S2.R03 (F6)), detector of a level in Part I | Corrected in Part I: the detector of a level is written G_{(K,o,xi^*)} (P1.S2.R02, R03; P1.S3.R16, R17 and remark; P1.S5.R14, R15); G_{Lambda_psi} is no longer printed, the detector of the cyclic level is G_psi as in Part 0 | Part 0 |
| D14 | audit c, 1; audit d, 4 | The group: Part 0 writes G = {+-1}^2 x A (multiplicative); Part I writes G = E_0 x A (additive) and G^x for the sign group | P1.S5.R09 is the reference: Part 0 (R0-1). In Part I: R09 notes Part 0's bracketing, defines tau_2, proves varpi(tau_2(t)) = th(t), and a closing paragraph matches the set of places, the place map and the thick places; the opening of P1.S4 and the comparison paragraph are worded so that they are true before and after the change of Part 0 | Part 0; audits c, d (Lean: `Frame.GG`, `toE`) |
| D15 | audit c, 2 | The count: no subscript N and "i odd" in Part 0; A_N and "i F_p not in Phi" in Part I; "inert in K" | Applied in Part I: note after P1.S4.R03 (equivalence of the two inner conditions); the remark shows that the inert primes of the host datum are the primes inert in Q(sqrt(-d)). Part 0 (R0-3) | Part 0; local (proof in the remark) |
| D16 | audit c, 3 and 7 | Main term at a = 0; G_zeta; the order of Phi | Confirmed: agree | audit c |
| D17 | audit c, 4; audit d, 7 | Lift index 0 <= j < m in the preamble of Theorem B; 1 <= j <= m in Part I and in Section 2 of Part 0 itself | Part 0 (R0-2): self-contradictory | Part 0 (`P0_S2_a.tex` l. 24 and 18 further places) |
| D18 | audit d, 8 | Domains of a_t and of the weights | Dismissed: under (Size) with x > 1, b > 0 both readings give the same gap on A_0 | audit d |
| D19 | audit c, 5; audit d, 10 | Letters: beta, chi_beta, G_beta, C, the constant of the thin scales, N_A, classes u, v (Part 0); phi, xi_phi, G_phi, C_L, theta, N, u_0, u, g (Part I) | Applied: declared in the comparison paragraph after P1.S5.R15 (beta is a character of the sign group, phi of E_0 x A, beta = phi o varpi). Neither side renamed; the classes are bound letters | Part 0 |
| D20 | audit c, 6; audit d, 9 | Labels (H1) to (H5): host conditions in Part 0, axioms of a host datum in P1.S4.R01; Part I called the host conditions (H) (i) to (v) | Corrected in Part I: P1.S5.R13 has (H1) to (H5); the axioms of P1.S4.R01 are (HD1) to (HD5) | Lean: `Formalism.HC.EAtH` (fields), `Deduction.CH.HostFactsS` (fields) |
| D21 | audit d, 9 | (Z): (Z1) to (Z5) before Theorem B; (Z1) to (Z23) in P0.S2.R04c; (Z) with (Size), (Thin), (Cost), (Rest) in P1.S5 | Applied in Part I: the comparison paragraph gives the correspondence. Part 0 (R0-4) for its two lists | Part 0 |
| D22 | audit d, 1 | Raw hosts (Part 0) against raw hosts with derived facts (Part I) | Applied in Part I: comparison paragraph and closing paragraph of R09. Part 0 (R0-5) | Part II (P2.S1.R05 (a), R06 (i)) |
| D23 | audit d, 2 | What a raw host consists of: Part 0, Section 1, says "a CM field E inside Q(zeta)" and leaves three conditions to "the congruence axioms" | Part 0 (R0-1): a number field, Galois over Q, with an embedding; CM is a derived fact (its own P0.S2.R03 (a1) says so) | audit d (Lean: `HostRaw`, field by field); Part 0 |
| D24 | audit d, 3 | Frame: (nu, A, A_0) in P0.S1; (nu, n, A, h, a_0) in P0.S2.R02; (nu, A, h, a_0) in P1.S5.R09 | Applied in Part I: R09 (a) names the form of P0.S2.R02. Part 0 (R0-1): Section 1 to use its own published tuple | Part 0 |
| D25 | audit d, 5 | Threshold x_1 with four arguments (Part 0) or three (Part I) | Applied: declared in the comparison paragraph (the number of Part I may be taken, whatever c is) | Part 0 |
| D26 | audit d, 6 | Theorem B for the cyclic level only (Part 0) or for every level | Applied: declared | Part 0 |
| D27 | audit d, 11 | "inert": primes inert in Q(sqrt(-d)) (P0.S1, Part I) or the narrower class of P0.S2.R03 (a7) | Applied in Part I: one sentence in the remark. Part 0 (R0-11) | Part 0 |
| D28 | audit d, 12 | Thick set as a subset of A_0 or as a set of integers | Confirmed: P0.S2.R03 (a6) states the relation | audit d |
| D29 | audit d, 13 | P0.S2.R03 (a1) refers to "the axioms of a raw host, recalled after P2.S1.R01"; the table has no raw-host notation | Part 0 (R0-12) | Part 0 |
| D30 | audit d, 14 | chi_{-d} as the quadratic character | Applied: A.1.7 (f) proves the identification. Part 0 (R0-10, recommended): two pointers | local |
| D31 | this pass | Sentences of Part 0 that are true only without Part I (R12 (b), (c), (d); "What this document contains"; the guide; the front page) | Part 0 (R0-9) | Part 0; `front_part0.tex` |

### E. Reading of Part I as its last reader

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| E1 | reading | Origin marks and Lean lines were not explained anywhere in Part I | Applied: paragraph "How to read Part I" at the head of P1.S1, with one pointer to P0.S1.R12 (b) | local: 61 results, all with a mark (58 F, 3 R) and a Lean line; 10 numbered remarks without |
| E2 | reading | Letters of Part I whose meaning differs from the table of Part 0 | Applied: notation paragraph at the head of P1.S1 (K, N, the local letters of Section 3, H, n, c, the function on characters written with the script l, kappa, theta, the variant theta) | local (search of each letter) |
| E3 | reading | References to later Parts | Confirmed: read in the generated bodies; each reads as a sentence | local |
| E4 | reading | Process words (audit, draft, blueprint, editor) in the printed text | Confirmed: none; they occur in comments only | local (search) |
| E5 | reading | The index n of summation together with n = order of A in one unit | Confirmed: does not occur | local |
| E6 | reading | Titles of P1.S5.R10 and R14 said "archive host", a term not defined | Corrected: "raw host" | local |
| E7 | reading | Level of detail: pointers "(formalized as ...)" | Confirmed: Part I has none; its proofs are written out, and the Lean lines were read by the audits (the three lines changed here were re-read) | local; Lean (A15, A29) |
| E8 | reading | A display of P1.S5.R09 was 55 pt too wide after tau_2 was added | Corrected: two lines | local (log) |
| E9 | reading | `rem:P1.S5.chid` quotes the decomposition law of quadratic fields | Left without a reference; said to be quoted for comparison only and not used (line 6 of section 4) | local |

### F. Open list of the editorial plan (`editorial_batch1.md`, sections 8 and 10)

| # | Source | What it was | What was done | How checked |
|---|---|---|---|---|
| F1 | 10.1, 10.2 | Declarations that the evidence files mark as statement-read or inferred | Confirmed: read by the proof-level checks of the four audits | local (audits) |
| F2 | 10.3 | The five referee reviews of earlier drafts | Dismissed: not read again; they concern superseded drafts and are answered in the evidence files | none |
| F3 | 10.4 | Exact text for the citation tasks | Applied (B1 to B4, B10, A6) | local |
| F4 | 10.5, 10.6 | C_0 in P1.S3; S_rho | See A3, A2 | local |
| F5 | 10.7 | Index n; occurrences of the script l; sense of the thick set in P1.S5 | Confirmed (E5); the script l is a function on characters throughout P1.S4, P1.S5 and never a prime (E2); the thick set is a subset of A_0 as in P0.S1 | local |
| F6 | 10.8 | Place of P1.S5.R08; positivity where the gap is used; Step 2 of the proof of P1.S4.R05 as cited by P1.S5 | Confirmed: done or checked by audits c and d | local (audits) |
| F7 | 10.9 | Lean: `Lnk.char_at`; the library's `RiemannHypothesis`; `core_gm`; fields of `HostRaw`, `HostDer`; roots of P14.S8.R02; statements of Theorems C, D, V | `Lnk.char_at`, `core_gm`: A29. `HostRaw`, (D1), (D2): audit d. The other 28 fields of `HostDer` are not used by Section 5 and were not read. The rest is outside Part I: dismissed | Lean (A29); audit d |
| F8 | 10.10 | Text of other Parts for the references Part I makes | Confirmed: `P14_S8.tex` (R01, R02, R03a), `P14_S7_a.tex` (R04, label and title), `P2_S1_a.tex` (R03, R05, R06) | Part XIV, Part II |
| F9 | 10.11 | Symbols used without definition; explanation of the marks | Applied (E1, E2) | local |
| F10 | 10.12 | Design entries of A.1.1 to A.1.5 | Blueprint-only (sec. "For the user's decision", 4) | none |
| F11 | 10.13 | The macro proposals were never compiled | Confirmed: all builds have 0 undefined control sequences | local (builds) |
| F12 | sec. 8, question 1 | Citations from memory: either a source, or the PDF marks them | Rewritten: the PDF marks them (B2) | web report |

Totals: 103 items (A 31, B 15, C 5, D 31, E 9, F 12). Confirmed 25; corrected 10; rewritten 8; applied 29; dismissed 18;
blueprint-only 4; Part 0 only (nothing to change in Part I) 7; left open and said so 2 (A27, E9). Of the 31 items of D, 14 require a change of Part 0
(7 of them together with a change made in Part I); they are the twelve entries of section 2.

## 2. REQUIRED OF PART 0

Not made: the files of Part 0 are not mine to edit. For each: file, anchor text (as it stands in the file of 2026-11-23), new text, reason.
Where Part 0 loses, the reason is one of: the Lean decides (L); definition P1.S5.R09 is the reference for host notation (H); Part 0 contradicts
itself (S); the sentence is true only for the document without Part I (I).

**R0-1. `P0_S1.tex`, paragraph "A frame ..." before Theorem B (l. 89), and Theorem B (l. 128).** Reasons H, L, S.

(a) Anchor: `A \emph{frame} (\cref{res:P0.S2.R02}, frames and ranks) consists of an integer $\pg\ge0$, a finite abelian group $A$ of order $n$ with a surjection onto $(\Z/2^{\pg+2})^\times/\{\pm1\}$, and a cyclic subgroup $\Azero$ on which this surjection is injective; $G=\{\pm1\}^2\times A$ and $f=2n$`

New: `A \emph{frame} $(\pg,n,A,h,a_0)$ (\cref{res:P0.S2.R02}, frames and ranks) consists of an integer $\pg\ge0$, a finite abelian group $A$ of order $n$, a surjection $h$ of $A$ onto $(\Z/2^{\pg+2})^\times/\{\pm1\}$ and an element $a_0\in A$ such that $h$ is injective on the cyclic subgroup $\Azero=\Z a_0$; its \emph{sign group} is $G^\times=\{\pm1\}^2\times A$, and $f=2n$`

(b) Anchor: `A \emph{raw host} over the frame (\cref{res:P1.S5.R09}, raw hosts) consists of primes $q\equiv3\ (8)$ and $d\equiv7\ (16)$, an integer $Q_S$, a CM field $E\subseteq\Q(\zeta_{Q_Sqd})$ containing $\Kd=\Q(\sqrt{-d})$ and an isomorphism $\Gal(E/\Q)\cong G$ under which the Artin map $\mathrm{art}\colon(\Z/Q_Sqd)^\times\to G$ satisfies the congruence axioms listed there.`

New: `A \emph{raw host} $\mathcal H$ over the frame (\cref{res:P1.S5.R09}, where the axioms \textup{(R1)} to \textup{(R5)} are stated in full) consists of primes $q\equiv3\ (8)$ and $d\equiv7\ (16)$ with $\bigl(\tfrac{-d}q\bigr)=1$; an integer $Q_S\ge1$ prime to $qd$ and divisible by $2^{\pg+2}$, where $\pg\ge2$, with $\bigl(\tfrac{-d}p\bigr)=1$ for every odd prime $p\mid Q_S$; a number field $E$, Galois over $\Q$, with an isomorphism $\Gal(E/\Q)\cong G^\times$, an element of square $-d$ on which $\Gal(E/\Q)$ acts through the second sign coordinate, and an embedding into $\Q(\zeta_{Q_Sqd})$; and a homomorphism $\mathrm{art}\colon(\Z/Q_Sqd)^\times\to G^\times$, the Artin map, subject to the congruence axioms \textup{(R5)}~(a) to~(e) listed there. That $E$ is a CM field is not an axiom: it is proved in Part~II (\cref{res:P2.S1.R05}); $E$ contains $\Kd=\Q(\sqrt{-d})$ by the element of square $-d$.`

(c) In the rest of the paragraph and in the conditions, the sign group is to be written `G^\times` at every place where it is now `G`. Anchors:
`Inside $G$ we use:`; `of its image in $G$, so that`; `For a character $\beta$ of $G$, $\chi_\beta$`; `$\Frob_p=\mathrm{art}(p)\in G$`;
`$\pl t\colon G\to G$ ($t\in A$) is the place map, which multiplies an element of $G$ by`; `it maps $G\setminus\Pl$ into $\Pl$`;
(H2), (H3), (H5), (Z3): `character $\beta$ of $G$` (four places, l. 110, 111, 113, 121); l. 115: `$G/\tau_1(\Azero)$`;
proof of Theorem B (l. 144): `an exact finite Fourier identity on $G$` and `over all characters $\beta$ of $G$`. In each, `G` becomes `G^\times`.

(d) New sentence at the end of the paragraph, after `both in Part~I).`:
`Part~I works in the additive group $G=(\Z/2\Z)^2\times A$. The isomorphism $\varpi\colon G^\times\to G$ of \cref{res:P1.S5.R09}~(e) carries $\Pl$, $\iota_d$, $\tau_1$, $\tau_2$, the place map and the thick places to the set $\Pl$, the element $s_d$, the maps $\mathrm{top}$ and $\mathrm{th}$, the place map and the thick places of Part~I; and for a character $\beta$ of $G^\times$ the character $\chi_\beta$ and the detector $G_\beta$ are the character $\xi_\varphi$ and the detector $G_\varphi$ of \cref{res:P1.S5.R12} for $\varphi=\beta\circ\varpi^{-1}$.`

(e) Theorem B (l. 128). Anchor: `let $H$ be a raw host over a frame $(\pg,A,\Azero)$ with $n=\abs A$` New: `let $\mathcal H$ be a raw host over a frame $(\pg,n,A,h,a_0)$`.
Anchor: `for $\Lev$, $H$ and $\Top$` New: `for $\Lev$, $\mathcal H$ and $\Top$`.

**R0-2. `P0_S1.tex`, lift index (l. 100, 102, 120, 128).** Reason S (Section 2 of Part 0 writes `1\le j\le m` at 19 places; Lean `Fin m`).
`($u\in A$, $0\le j<m$)` -> `($u\in A$, $1\le j\le m$)`; `\sum_{j<m}` -> `\sum_{j=1}^{m}`; `for $u\in\Azero$, $j<m$, $\rho\in\Pl$:` -> `for $u\in\Azero$, $1\le j\le m$, $\rho\in\Pl$:`; `(w_{u,j})_{u\in A,\,j<m}` -> `(w_{u,j})_{u\in A,\,1\le j\le m}`.

**R0-3. `P0_S1.tex`, the count (l. 91, 95).** Reason L (the formal count carries the truncation parameter; `ASK`).
Anchor: `the \emph{inert count} $\ASK(a',t,w)$ (\cref{res:P1.S4.R03}, Part~I, \S4) is the non-negative number`
New: `the \emph{inert count} $\ASK(a',t,w)$ is the number $\ASK_N(a',t,w)$ of \cref{res:P1.S4.R03} (Part~I, \S4), formed for the host datum of the raw host (\cref{res:P1.S5.R09}~(f)) with $N=N_{\ASK}$, which we suppress from the notation. Transported to $G^\times$, it is the non-negative number`
Anchor: `and $\mathcal A_d$ is the analogous sum over the powers of $d$ and the inertia coset at $d$ (Part~I, \S4)`
New: `and $(\log d)\mathcal A_d$ is the second term of the definition in \cref{res:P1.S4.R03}, a sum over the powers of $d$ and the inertia coset at $d$; for a prime $p$ inert in $\Kd$ the condition ``$i$ odd'' is the condition $iF_p\notin\Pl$ of that definition`

**R0-4. `P0_S2_b.tex`, remark before the table of symbols (l. 484).** Reasons S, I.
Anchor: `Whether further letters have second meanings in the other Parts was not examined for this document.`
New: `The label \textup{(Z)} is used for two lists: \textup{(Z1)} to \textup{(Z5)} before Theorem~B are the size conditions of a raw host (they are the conditions \textup{(Z)} of Part~I, \S5, see the comparison after \cref{res:P1.S5.R15}), and \textup{(Z1)} to \textup{(Z23)} in \cref{res:P0.S2.R04c} are the size conditions of a point. For Part~I the letters with a second meaning are listed at the beginning of Part~I; for the other Parts this was not examined.`

**R0-5. `P0_S1.tex`, after Theorem B (l. 140).** Reasons I, L.
Anchor: `The statement is complete up to the congruence axioms of a raw host and the term $\mathcal A_d$ at $d$, which are those of Part~I, \S\S4--5, of the full paper and are not reproduced here.`
New: `The congruence axioms of a raw host and the term at $d$ of the count are those of Part~I (\cref{res:P1.S5.R09,res:P1.S4.R03}). Part~I proves the theorem for every level and for raw hosts with the derived facts \textup{(D1)} and \textup{(D2)} (\cref{res:P1.S5.R15}); every raw host has these facts (Part~II, \cref{res:P2.S1.R05,res:P2.S1.R06}). The threshold found there is explicit and does not depend on $c$; the correspondence of the notation is given in the comparison after \cref{res:P1.S5.R15}.`

**R0-6. `P0_S1.tex`, text after Theorem A (l. 78).** Reason L (`Measurable g` for a function on the reals).
Anchor: `let $g\colon\R\to\R$ be measurable with` New: `let $g\colon\R\to\R$ be Borel measurable with`.

**R0-7. `P0_S2_a.tex`, P0.S2.R01 (3) (l. 17).** Reason L (`ZeroFreeAll` and `EveryCharacter` are two declarations, joined by `UpperTheory.Top.imprimitive`).
Anchor: `which is the generalised Riemann hypothesis for Dirichlet $L$-functions in the form of the Main Theorem (\cref{res:P0.S1.R01}; its case $\chi=1$,`
New: `which is the statement $\mathrm{HP}_{\mathrm{prim}}$ of \cref{res:P1.S1.R02}; by \cref{res:P1.S1.R04}~(b) it is equivalent to the Main Theorem (\cref{res:P0.S1.R01}), which is the same statement for all Dirichlet characters (its case $\chi=1$,`

**R0-8 (recommended). `P0_S1.tex`, proof of P0.S1.R02 (l. 35 to 43).** Reason S (in the same document `\Lambda` is the von Mangoldt function and the kernel of `\Lev`; A.1.1 (e), which the proof cites, writes `\kappa_\chi`, `\mathrm{rn}`).
Anchor: `with $\chi(-1)=(-1)^{\mathfrak e}$, $\mathfrak e\in\{0,1\}$, put $\Gamma_\R(s)=\pi^{-s/2}\Gamma(s/2)$ and $\Lambda(s,\chi)=\Gamma_\R(s+\mathfrak e)L(s,\chi)$; then $\Lambda(1-s,\bar\chi)=N^{s-1/2}\,w(\bar\chi)\,\Lambda(s,\chi)$ for a constant $w(\bar\chi)$`
New: `with $\chi(-1)=(-1)^{\kappa_\chi}$, $\kappa_\chi\in\{0,1\}$, put $\Gamma_\R(s)=\pi^{-s/2}\Gamma(s/2)$ and $\widehat L(s,\chi)=\Gamma_\R(s+\kappa_\chi)L(s,\chi)$; then $\widehat L(1-s,\bar\chi)=\mathrm{rn}(\chi)\,N^{s-1/2}\,\widehat L(s,\chi)$ for a constant $\mathrm{rn}(\chi)$ (\cref{res:A.1.1}~(e); in detail \cref{res:P1.S1.R06})`
and in the rest of the proof `\mathfrak e` -> `\kappa_\chi` (or `\kappa_{\chi^*}`), `\Lambda(\cdot,\cdot)` -> `\widehat L(\cdot,\cdot)`, `The value of $w$` -> `The value of $\mathrm{rn}(\chi)$`. The mathematics is unchanged (w(chi-bar) = rn(chi)).

**R0-9. Sentences true only for the document without Part I.** Reason I. Each anchor is a sentence under a `% INSTALLMENT` marker; the three Part 0 files have 55 such markers (39, 10, 6), and all of them have to be read again; those found false in this pass:

- `P0_S1.tex` l. 7: `This document consists of Part~0 (the present section and \S2) and of Appendix~A.1. Parts~I to~XIV,` -> `This document consists of Part~0 (the present section and \S2), of Part~I and of Appendix~A.1. Parts~II to~XIV,`; and `Accordingly this document contains the statements of the six theorems A, B, C, D, V and G, but not their proofs:` -> `Accordingly this document contains the statements of the six theorems A, B, C, D, V and G and, in Part~I, the proofs of Theorems~A and~B, but not the proofs of the other four:`.
- l. 20: `these Parts are not contained in the present document` -> `of these Parts only Part~I is contained in the present document`; `are proved in Part~I of the full paper` -> `are proved in Part~I (\cref{res:P1.S3.R16,res:P1.S5.R15})`.
- l. 69: `These are the definitions of Part~I, \S2, of the full paper` -> `These are the definitions of Part~I, \S2`.
- l. 82: `proved in Part~I, \S3, of the full paper` -> `proved in Part~I, \S3`. l. 87: `are defined in Part~I, \S\S4--5, and Part~II, \S1, of the full paper` -> `are defined in Part~I, \S\S4--5`. l. 144: `Proved in Part~I, \S5, of the full paper` -> `Proved in Part~I, \S5`.
- l. 464 (R12 (b)): `In the present document the only result of origin \Origin{R} is \cref{res:A.1.5}.` -> `In the present document the results of origin \Origin{R} are \cref{res:P1.S1.R04,res:P1.S2.R10,res:P1.S2.R11,res:A.1.5}.`
- l. 467 (R12 (c)): `Part~I, as it was written when this document was prepared, cites no other entry of Appendix~A, apart from \cref{res:A.1.5}, which it cites for comparison only.` -> `Part~I cites in addition \cref{res:A.1.6,res:A.1.7} (standard theorems of real and complex analysis; quadratic reciprocity), and \cref{res:A.1.5} for comparison only.`
- l. 470 (R12 (d)): after `and the chapters of Davenport's book were confirmed in its second edition.` insert `For \cref{res:A.1.6,res:A.1.7} and for two references of \cref{res:A.1.1}~(g) not even the place cited could be confirmed: the theorem numbers of Rudin's and of Serre's books, a section of Titchmarsh's book and a corollary of Montgomery and Vaughan are given as recalled, as the opening of Appendix~A.1 says. For the library Mathlib, the public documentation of November 2026 was read, not the version pinned by the archive.`
- l. 476 (R12 (d), list): `The proofs of Theorems~A, B, C and~D are in Parts~I, II and~XIV of the full paper, which are written but are not part of this document;` -> `The proofs of Theorems~A and~B are in Part~I of this document. The proofs of Theorems~C and~D are in Parts~II and~XIV of the full paper, which are written but are not part of this document;`
- l. 497 (R12 (f)): `The present document consists of Part~0 and Appendix~A.1.` -> `The present document consists of Part~0, Part~I and Appendix~A.1.`
- `P0_S2_a.tex` l. 17: `(this is the terminology of Part~I of the full paper, in its definition` -> `(this is the terminology of Part~I, in its definition`.
- `P0_S2_b.tex` l. 484: `References to Parts other than Part~0 point to the full paper, which contains the full definition and is not part of this document;` -> `References to Parts other than Parts~0 and~I point to the full paper, which contains the full definition and is not part of this document;`
- `front_part0.tex` (the joint build used it unchanged, so the first page of the test PDF is that of the document without Part I): the title lines `Part 0: the theorems and the strategy` / `with Appendix A.1` / `Installment of 23 November 2026`; `Appendix~A.1 gives five classical theorems in the form in which they are used. The proofs of the six theorems are \emph{not} in this document:` -> `Part~I proves Theorems~A and~B. Appendix~A.1 gives seven classical statements in the form in which they are used. The proofs of Theorems~C, D, V and~G are \emph{not} in this document:`; and the three numbers. What this pass can supply for them: numbered statements compared with the Lean: 43 + 61 (the four audits of Part I: 54 exact, 7 deviations, none wrong); statements changed in Part I: 10 by the audits (5 in P1.S3, 3 in P1.S4, 2 in P1.S5) and 13 by this closing edit (section 3; notation, labels and citations, two with new content); citations: 23 + 31 rows of `citations_P1.md` (17 confirmed, 10 partly, 4 without a source to check). The sentence `Every proof printed here was checked line by line against the formal proof` holds for Part I in the sense of the proof-level checks of the four audits; the sentence on the citations needs the exception of B2.

**R0-10 (recommended). Pointers to A.1.7.** `P0_S2_a.tex` l. 250, (S7): `since $d\equiv3\pmod4$, it is the character $(\tfrac{-d}{\cdot})$ of $\Kd$.` -> `since $d\equiv3\pmod4$, it is the character $(\tfrac{-d}{\cdot})$ of $\Kd$ (at the primes: \cref{res:A.1.7}~(f), which applies because $d\equiv7\pmod{16}$).` `P0_S2_b.tex` l. 287, (V2): `Here $\bigl(\tfrac{-d}{\cdot}\bigr)$ is the Kronecker symbol; at $p=2$ its value is $1$, because $-d\equiv1\pmod8$.` -> `Here $\bigl(\tfrac{-d}{\cdot}\bigr)$ is the Kronecker symbol (\cref{res:A.1.7}); at $p=2$ its value is $1$, because $-d\equiv1\pmod8$.` The published sentences are correct as they stand; the change only adds the place where the symbol is defined and the identity proved. (A.1.7 (f) is stated for d = 7 mod 8, the case that occurs; the sentence of (S7) for d = 3 mod 4 is the general fact and is not proved in this document.)

**R0-11. `P0_S2_a.tex`, P0.S2.R03 (a7) (l. 99).** Reason S (the word "inert" has two meanings inside Part 0).
Anchor: `and \emph{inert} if not.` New: `and \emph{inert} if not. In this classification the word inert is narrower than in Section~1 and in Part~I (\cref{res:P1.S4.R03}), where a prime is inert if it is inert in $\Kd$: those primes are the primes of the classes signal and inert together.`

**R0-12. `P0_S2_a.tex`, P0.S2.R03 (a1) (l. 92).** Reasons H, I.
Anchor: `(the axioms of a raw host, recalled after \cref{res:P2.S1.R01}, and the field conditions of \cref{res:P2.S5.R05})`
New: `(the axioms \textup{(R1)} to \textup{(R5)} of a raw host, \cref{res:P1.S5.R09}, and the field conditions of \cref{res:P2.S5.R05})`

Not required of Part 0 (Part I changed or declared instead): the numbering of the end results; the symbol G_K; the labels (H1) to (H5); the name
"cyclic level"; the letters C, the constant of the thin scales, N_A, beta, chi_beta, G_beta; the threshold x_1 with four arguments; the restriction of Theorem B to the cyclic level.

## 3. CHANGED OR ADDED RESULTS

Compared unit by unit with the copies made before the edit (`scripts/changed_results.py`): 13 numbered results and 6 remarks have a changed
statement; 6 Lean lines changed; no result was added or removed in this pass, and no label or origin mark changed.

**Numbered results whose statement changed** (what changed):

- `res:P1.S1.R02`: the two citations of A.1.1 name their parts (a), (b). No change of content.
- `res:P1.S2.R01`: in (3), "entire" is attributed to P1.S1.R02 (3) and L(1, chi) != 0 to A.1.2. No change of content.
- `res:P1.S2.R02`: the detector of a level is written G_{(K,o,xi^*)}; G_{Lambda_psi} is not printed; (4) adds that the set Lambda_psi is also called the cyclic level. Notation and one name.
- `res:P1.S2.R03`: the same symbol. Notation.
- `res:P1.S3.R16`, `res:P1.S3.R17`: the same symbol. Notation. (R17: Lean line reordered.)
- `res:P1.S4.R01`: the axioms are labelled (HD1) to (HD5); one sentence on the labels. No change of content.
- `res:P1.S5.R09`: note on Part 0's form of a frame; tau_2(t) = (-1, 1, t) defined; note on Part 0's bracketing; (R1) cites A.1.7; **(e)(1) asserts in addition varpi(tau_2(t)) = th(t)** (proved in one line); new closing paragraph on the correspondence with the Introduction. The axioms (R1) to (R5), (D1), (D2) are unchanged.
- `res:P1.S5.R10`: title ("A raw host gives a host datum").
- `res:P1.S5.R13`: the five conditions are labelled (H1) to (H5). No change of content.
- `res:P1.S5.R14`: title; labels; detector symbol in (iv).
- `res:P1.S5.R15`: labels; detector symbol. (Lean line reordered; note and comparison paragraph after it.)
- `res:A.1.7`: the Kronecker symbol at 2 is defined; **new part (f)**.

For reference: `res:A.1.6`, `res:A.1.7` and part (g) of `res:A.1.1` are new with respect to the published appendix; they were added by the extension of the same day (`appendix_P1.md`), before this pass, and of these only A.1.7 was changed here.

**Remarks whose text changed:** `rem:P1S2-hurwitz` (one citation), `rem:P1S3-landau` (B3), `rem:P1S3-scheme` (first / second declaration; symbol), `rem:P1.S5.chid` (A.1.7 (a), (f); inert primes; classes of P0.S2.R03 (a7)), `rem:P1.S5.count` (label (H5)), `rem:A15-compare` (B3).

**Lean lines changed:** P1.S3.R17 (order), P1.S5.R12 (`Lnk.char_at` removed), P1.S5.R15 (order), A.1.4 (note on a library name), A.1.6 (full library names), A.1.7 (note that (f) is no declaration).

**Proofs or notes changed without a change of the statement:** P1.S1.R04, R05, R06 (parts of A.1.1; A.1.6 (h); imaginary unit; the name of rn; one section number);
P1.S2.R04, R06, R08, R09, R10 (citations of A.1.1 (g) and A.1.6 in place of book references); P1.S3.R01, R02, R08, R11, R14 (the same);
P1.S4.R05, R06 (labels (HD1) to (HD5)), P1.S4.R09 (A.1.1 (g), A.1.6 (e)); the note after P1.S4.R03; P1.S5.R04 (labels); A.1.1 (references for (g)), A.1.6 (chapters, flag).
Also changed, outside the numbered units: the openings of the five sections of Part I and of A.1, the conventions of P1.S2 (order of vanishing) and the notation paragraph of P1.S3.
No proof was changed in its mathematics.

## 4. WHAT REMAINS OPEN

No Ledger remark was needed in Part I: nothing in its proofs is taken from the formalization without being written out. What follows was not
checked or not settled; each line names the place where the text says so, or says that the text does not rest on it.

1. **The library at the pinned version.** "Where a Lean line, a remark or the appendix names a theorem of the library Mathlib, its statement was read in the public documentation of the library as it stood in November 2026 and compared with the place where the archive calls it; the library at the version pinned by the archive was not read." (head of Part I). Also not checked: the export that makes `isCompact_closedBall` available at the root; verbatim wording of the library statements.
2. **Theorem numbers of four books.** "No copy of Rudin's two books or of Serre's book could be consulted when this text was prepared: the chapters and theorem numbers cited from them, the section of Titchmarsh's book cited for A.1.1 (g) and Corollary 1.16 of Montgomery and Vaughan cited there are given as we recall them [...] and were not compared with the printed works." (opening of A.1). The numbers are: Rudin, Real and Complex Analysis, 1.26, 1.34, 1.38, 7.26, 10.18, 10.20, 10.28; Rudin, Principles, 2.41, 5.10; Serre, Ch. I, 3, Theorems 5, 6; Titchmarsh 2.1; Montgomery and Vaughan, Corollary 1.16. The bibliographic data of the books of Apostol, Rudin and Serre are also as recalled.
3. **Comparison of P1.S3.R13 with the literature.** "The works of Knapowski and Turan, of Pintz and of Kaczorowski and Pintz were not read for the present text: what is said about them is taken from the survey, from the paper of Johnston and Trudgian and from a review, [the theorem] was not compared with their statements in detail, and no claim of priority is made for it." (remark after P1.S3.R13). Whether Turan's book contains a windowed one-sided criterion was not checked either (`citations_P1.md`).
4. **The PDF was not looked at.** Line breaks, the look of the long subscript G_{(K,o,xi^*)} and of the two-line display in P1.S5.R09 were not seen; the logs report no overfull box above 10 pt outside Lean lines (14 in the joint build, the largest 47 pt, all single Lean identifiers that were there before).
5. **Formal declarations of Part XIV.** `UpperTheory.Comparison₂.level_gm_le_on_family_scales` (body), `EAt`, `FamCore`, `FamP`, `ChainTied`, and the hypotheses of `Deduction.ch_top`: not unfolded. No sentence of Part I rests on them (P1.S3.R17 and P1.S5.R15 are stated with abstract hypotheses); they belong to P14.S7.R04.
6. **Decomposition law of quadratic fields.** Quoted without a reference in `rem:P1.S5.chid`, "for this comparison only; it is not used in this Part".
7. **Standard facts used without a reference:** products and regrouping of absolutely convergent series (proof of P1.S2.R06), the fundamental theorem of calculus, the exponential series, Lagrange's theorem, the Chinese remainder theorem. Left as they are.
8. **Part 0.** Until the twelve changes of section 2 are made, the joint PDF contains the disagreements listed there (the letter G for the sign group, the lift index from 0, the tuple of a frame, the description of a raw host, the sentences on what the document contains, the first page). Part I declares the correspondence at each place where it could.
9. **Numbers of the appendix.** Inside its section the published entries keep their places (1 to 5, remark 6; A.1.6 and A.1.7 are 7 and 8). The first digit changes from 3 (published document) to 8 (joint build), because the five sections of Part I stand before the appendix. Only the build can avoid this (a section number of its own for the appendix).
10. **Later Parts.** Parts II and XIV cite P1.S5.R13 (`P2_S4_a`, `P2_S5`, `P14_S7_a`, `P14_S8`) and P1.S4.R01 (`P14_S6`, `P14_S7_b`), and Part XIV speaks of the level of P1.S5.R15. Where they name single host conditions, the axioms of a host datum or the detector of a level by the old labels and symbol, they must follow (H1) to (H5), (HD1) to (HD5) and G_{(K,o,xi^*)} when they are released. Not examined line by line.

## 5. Final build

Single builds, `python build_section.py sections/<file>.tex --name <key>_closure`, each with 0 undefined control sequences and 0 multiply defined labels:
P1_S1 8 pages, P1_S2 18, P1_S3 19, P1_S4 16 (10 overfull boxes above 10 pt, Lean identifiers, as before), P1_S5 28 (2, Lean identifiers, as before), P15_S1 12.

Joint build, `python build_standalone.py --name Part0_I_test --front front_part0.tex --toc --out build/Part0_I_test.pdf P0_S1 P0_S2_a P0_S2_b P1_S1 P1_S2 P1_S3 P1_S4 P1_S5 P15_S1`:

```
OK  Part0_I_test  pages=179
  references replaced by words: 117  {'Appendix A': 2, 'Part II': 31, 'Part III': 27, 'Part IV': 1, 'Part IX': 1, 'Part VI': 5, 'Part X': 10, 'Part XI': 1, 'Part XII': 1, 'Part XIII': 1, 'Part XIV': 37}
  still undefined in the PDF: 0 []
  not found in the blueprint: 0 []
  references to labels other than results outside the installment: 0 []
  undefined control sequences: 0 | missing characters: 0 | overfull boxes > 10pt: 14 (max 47pt)
```

No reference is unresolved. Of the 117 references replaced by words, 10 are in Part I and none in the appendix (`scripts/outrefs.py`); the other 107 are in Part 0:

| File | Label | Printed as |
|---|---|---|
| P1_S1 (opening) | res:P14.S8.R02 | Part XIV (Corollary "All Dirichlet characters; the Riemann hypothesis") |
| P1_S1 (opening; numbering paragraph) | res:P14.S8.R03a, twice | Part XIV (Theorem "Main theorem: the five statements") |
| P1_S3 (opening; remark after R17) | res:P14.S8.R01, twice | Part XIV (Theorem "The final quantifier chain") |
| P1_S5 (opening) | res:P14.S8.R01 | the same |
| P1_S5 (opening; note after R15) | res:P14.S7.R04, twice | Part XIV (Theorem "The detector bound at tied scales") |
| P1_S5 (closing paragraph of R09) | res:P2.S1.R05, res:P2.S1.R06, res:P2.S1.R03 | Part II (Proposition "E is CM; complex conjugation; CM type"), Part II (Proposition "Frobenius, inertia and decomposition groups of E"), Part II (Proposition "Artin map and host field") |

Inside Part I and the appendix there are 576 references to labels of the nine files, all resolved.

## For the user's decision

1. Section 2: twelve changes of Part 0 (two of them recommended only), among them the first page.
2. The numbering of the appendix (line 9 of section 4).
3. Whether the theorem numbers of Rudin, Serre, Titchmarsh and Montgomery and Vaughan are to be confirmed from copies before release; until then the PDF marks them (B2).
4. Blueprint-only corrections, not applied anywhere: first root of P1.S3.R17 (`level_of_tiedWin`) and of P1.S5.R15 (`core_gm`); `GlobalTheory.HkLocal.logDeriv_local` out of the roots of P1.S2.R13; `Lnk.char_at` out of the roots of P1.S5.R12; titles of P1.S5.R10 and R14 ("archive host"); sketch of P1.S5.R02 ("host datum"); lines for A.1.6 and A.1.7 (with part (f)) and the sketch of A.1.1 (parts (a) to (g)); the design title of A.1.5 contains the words "the windowed form is new", which the text does not print and should not.
5. Files cached by the fetch tool of the citation check in a `.claude` folder and in the scratchpad (`citations_P1.md`, "Side effects"): not touched.
6. `rem:P1.S5.chid` quotes the decomposition law of quadratic fields without a reference (line 6 of section 4); a reference could be added to A.1.7 once a copy of a book is at hand.
