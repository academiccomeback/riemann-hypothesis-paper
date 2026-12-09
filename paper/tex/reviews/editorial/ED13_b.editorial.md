# Editorial pass ED13_b (2 Dec 2026): P13_S4_e, P13_S4_f, P13_S4_g, P13_S4_i, P13_S4_j, P13_S5_a, P13_S5_b, P13_S5_c, P13_S6

All nine section files were changed, and each has an "EDITORIAL, 2 DEC 2026" section appended to its evidence file. Line endings are kept: LF in e, g, i, j and S5_b; CRLF in f, S5_a, S5_c and S6.

Builds (`build_section.py ... --name <key>_ed2`) all succeeded with 0 undefined control sequences and 0 multiply defined labels:

| file | pages |
|---|---|
| P13_S4_e | 40 |
| P13_S4_f | 28 |
| P13_S4_g | 32 |
| P13_S4_i | 35 |
| P13_S4_j | 33 |
| P13_S5_a | 44 |
| P13_S5_b | 25 |
| P13_S5_c | 45 |
| P13_S6 | 20 |

Every label newly cited by `\cref` exists in a section file; I checked each one by Grep. The undefined references in the builds are all to labels in other files.

## APPENDIX A CITATIONS

### P13_S4_e
- **res:A.9.19** (completion of a Noetherian local ring): **cited** in the proof of `res:P13.S4.R03.L2`, paragraph "The global form of (T3)", line 54. It replaces the reference to Matsumura, Ch. 3, Sections 7 and 8.
  - The entry covers everything the paragraph uses: (a) flatness of the completion and compatibility with intersections of submodules; (b) A/I equals its completion modulo I for an m-primary I, and lengths are preserved.
  - R_0 = O_{K_0,(lambda)} is Noetherian local, so the entry applies there.
- **res:A.7.12** (characters trivial on determinant one): **cited** in the proof of `res:P13.S4.R03.L4` (iv), line 112.
  - A = O_E/M_l is finite. Its residue fields have at least 4 elements, as the preceding sentence of the proof shows.
  - The entry also needs "constant rank". Lambda_j = L_j/M_l L_j is projective of constant rank r, because L_j is a lattice of rank r over the Dedekind ring O_E. I added this to the sentence.
  - The Lean form (`GlobalTheory.char_eq_one_of_inverse_reduction_det_one`) agrees.

### P13_S4_f
- **res:A.8.19**: **cited** at two places.
  - Part (i), in the proof of `res:P13.S4.R29.L11` (b), line 130, with r rows and r columns (r = mathsf r). It replaces Jantzen and the phrase "requested as an Appendix A entry".
  - Part (iii), in the proof of `res:P13.S4.R29.L13` (d), line 204, next to the existing `res:A.8.5` (i).
- **res:A.8.20**: **cited** as (a) and (c) in the proof of `res:P13.S4.R29.L14` (a), line 222. It replaces Fulton--Harris and "requested as an Appendix A entry". The data are N = qbar, M = V^L, T = E_{hat gamma hat gamma'}, and U the trivial factor (Q^p)^{tensor i}. The hypotheses hold as follows:
  - The relations are L11 (a).
  - Diagonalisability of the E_{hat gamma hat gamma} holds because they act on V_rho by scalars and preserve V^L. I added a clause saying so.
  - "Every highest weight vector has weight kappa" holds because V^L is irreducible with highest weight vector hw_nu of weight kappa. The same paragraph shows this.
  - Part (c) of the entry is then exactly L14 (a).

### P13_S4_g
- **res:A.1.17** (pi(y) < 1.26 y/log y): **cited** in the proof of `res:P13.S4.R47.L7`, line 229, where L15 is applied. The Rosser--Schoenfeld bibliographic data were dropped and the names kept.
  - `res:P13.S4.R47.L15` assumes the bound as a hypothesis of its statement, so the bound is discharged at L7 and not cited inside L15.

### P13_S4_i
- **res:A.4.35** (Weber values generate ray class fields): **cited** in the proof of `res:P13.S4.R10a.L9`, line 192. It replaces the citation of `res:A.4.5` (a), the main theorem, which does not itself state that the Weber values lie in the ray class field.
  - Lambda_H = O_K with K = Q(sqrt(-d)), and d is a prime with d = 7 mod 16 (Lean `Host.d_mod`). So K is not Q(i) or Q(sqrt(-3)), and the entry applies.
- **res:A.5.26** (Weil data): **cited** in the proof of `res:P13.S4.R10a.L5` (b), line 209.
  - Part (c), with nu_S = nu_T = nu = delta_c, gives the twist formula nu(y)nu(x)^{-1}. delta_c is a finite-order Hecke character trivial on the ideles of F^+.
  - Part (b) gives the agreement of two Weil data on theta functions.
  - The Lean statements `exists_weilDatum_twist` and `weilDatum_unique`, with the standard character, are those used.

### P13_S4_j
- **res:A.9.20**: **cited** as (a) and (b) in Step 3 of the proof of `res:P13.S4.R43.L13`, line 201, replacing Matsumura, Section 22. R is complete Noetherian local, the components of [N] have no constant term, and their reductions generate an ideal containing a power of (X) by Step 2.
- **res:A.9.23**: **cited** as (a) in the proof of `res:P13.S4.R43.L21` (a), line 125, replacing EGA IV_4 and BLR, and as (b) in the proof of (c), line 129 (formal étaleness).
- **res:A.9.26**: **cited** as (a) in Step 1 of the proof of `res:P13.S4.R43.L13`, line 197 (B(Omega)[N] is finite), replacing Mumford, Section 4.

### P13_S5_a
- **res:A.12.15** (Hecke's Eisenstein series of parallel weight two): **cited** in the proof of `res:P13.S5.R05.L6`, line 250, replacing Hecke, Siegel and Shimura. The entry states L6 with D_F = |d_F| and Z the continuation of `res:A.4.7` (c).
  - L7, L16 and L17, also named in the brief, use the result only through L6, so they are not cited separately. L16 (c) uses only the notation N(z;p); L7 takes G "as in L6"; L17 (a) applies (H1), (H4) and (H5) of L6.

### P13_S5_b
- **res:A.4.32** (values of Hecke characters of type A_0): **cited** in the proof of `res:P13.S5.R06`, family (i) of (C3), line 132, replacing Weil (1956) and Serre. The characters there are of type A_0: those of even type directly, and eta through its half twist eta ||.||^{1/2}.

### P13_S5_c
- **res:A.4.34** (bounded in vertical strips): **cited** at three places:
  - in the proof of `res:P13.S5.R11.L4`, item "Strip bounds", where the Neukirch reference was dropped;
  - in the proof of `res:P13.S5.R11.L15` (b), at its first sentence and again at the Phragmén--Lindelöf step;
  - in `rem:P13.S5.R11.L4.ledger`.
- **res:A.1.13**: **cited** as (a) in the proof of `res:P13.S5.R11.L15` (b), replacing Titchmarsh. Lambda_c is entire and bounded on the strip by A.4.34, with the same bound C on both boundary lines; this is the max form (a), as in `HeckeLOneBound.pl_strip`.

### P13_S6
- List A is empty.

Summary: 14 (file, entry) pairs are cited and none is left uncited.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P13_S4_e | P13_S4_b (pass 1) | top datum of R23 "described, not unfolded" | already satisfied (obsolete) | (O8) of file b now unfolds it, and this file makes no claim about unfolding. |
| P13_S4_e | P13_S4_h (pass 1) | forward reference to R08.D1 from chunk d; notation of index objects differs between d, e and h | not for this file | This is a joint notation decision for d, e and h. In e the index objects use rho_j, V°_j, varsigma, n_Z(j), E_{v,j}; in h they use varrho_j, V^0_j, varsigma, z_j and a sans-serif E_{v,j}; d uses k^O, m^O. Left for the chief editor. |
| P13_S4_e | P13_S4_i (pass 1) | the two ledgers (R03 and R10a.L9) should cite each other on the field of definition | already satisfied | R10a.L9 cites R03.L5 (P13_S4_i, line 196). |
| P13_S4_e | P13_S4_b (pass 2) | (O8) now unfolds the top datum | already satisfied | Informational; the references "(O4), (O8) of R23" stand. |
| P13_S4_e | P13_S4_i (pass 2) | carried forward, with the e note resolved | already satisfied | — |
| P13_S4_e | P13_S4_i (pass 2) | R03.L5 is now cross-referenced from R10a.L9 | already satisfied | — |
| P13_S4_f | P13_S4_g (pass 1) | rename h_0 = floor(h) (clash with the Hodge h_0 of C.3/C.4) | not for this file | h_0 has at least three meanings in the paper (P0/P16: 2 ceil(x^{c_h}); App. C: Hodge exponent; P13_S4_f/g: floor(h)_+, defined locally at f line 22). Renaming it is a paper-wide notation decision. |
| P13_S4_f | P13_S4_g (pass 2) | same h_0 clash | not for this file | Same as the previous row. |
| P13_S4_i | P13_S4_e (pass 2) | R10a.L9 can cite R03.L5 directly | already satisfied | It already does (line 196). |
| P13_S4_j | P13_S4_b (pass 1) | R23 (file b) cites R43(a), which is printed later | not for this file | Concerns the order of results across files. R43 uses nothing of R15 to R23. |
| P13_S4_j | P13_S4_e (pass 1) | R43 note: (a)–(c) are (HT_p), (Av_p), (Up_p) of R39.D4, used in R03 (G6) via leafDepth_all_record | applied | Added a paragraph to `rem:P13.S4.R43.ledger`. The Lean names HTFSt, AvFSt and UpFSt appear on both \Lean lines, and `leafDepth_all_record` applies the three ChF chart theorems (read with src). |
| P13_S4_j | P13_S4_b (pass 2) | same forward reference R23 → R43(a) | not for this file | Same as the earlier row. |
| P13_S4_j | P13_S4_e (pass 2) | note that (a)–(c) are (HT_p), (Av_p), (Up_p) | applied | The same paragraph covers it. |
| P13_S5_b | P6_S7_a (pass 1) | cite the transport items of the P6.S7 ledgers | obsolete (superseded by pass 2, which was applied) | — |
| P13_S5_b | P13_S5_c (pass 1) | IsTor, IsDenom, IsTorVal and IsSqOf are named only in ledger (iii) | obsolete | The ledger has no such item and the four predicates are no longer named in b. Toric values are defined in the statement of R06. |
| P13_S5_b | P6_S7_a (pass 2) | cite item (3) of res:P6.S7.R05.ledger | applied | Line 106 and ledger item (2) at line 153: "item (4) of R05.ledger and item (1) of R06.ledger" became "item (3) of R05.ledger". Checked against P6_S7_a as it stands now. |
| P13_S5_b | P6_S9_c (pass 2) | new lemma: grid data with constants (1, C_F, b) exist | needs a writer | Lean entry points: `GlobalTheory.ChiGridModel.exists_gridData`, `RowEx.GridExPf.exists_places_of_cls`, `GridChars.nonempty_chars`, `ChiGridModel.nonempty_vertices` (first component of `RowEx.twisted_grid_existence_of_identity`). Each has a cone of several hundred declarations, so this is not a short definition. |
| P13_S5_b | P13_S5_c (pass 2) | the predicates are now unfolded in (V4) of P13_S5_c; cross-reference them | obsolete | b no longer names these predicates. |
| P13_S5_b | P14_S4_e (pass 2) | the reference to rem:P14.S4.R16.ledger still works | already satisfied | The label exists (P14_S4_e, line 256). |
| P13_S5_c | P6_S6_a (pass 1) | align any "places of E" wording for (H6)–(H10) | already satisfied | The file speaks of no places of E for these tuples; line 111 only names "the five conditions of the character tuples". |
| P13_S5_c | P6_S9_a (pass 1) | the CM-theta inputs are not res:P6.S9.R01; cite its ledger | applied | Applied together with the pass-2 request (next rows). |
| P13_S5_c | P13_S5_b (pass 1) | "toric value" is defined in R06, and (Q7) may cite it | already satisfied | Toric values are defined in Convention (V4) of this file. |
| P13_S5_c | P14_S7_a (pass 1) | write the passage to base-level rows in the general form (rowsHold0) | obsolete | The passage has since been written in Part XIV as res:P14.S7.R06a.L1 (see the pass-2 row). |
| P13_S5_c | P6_S9_a (pass 2) | same, with suggested wording (inp_all; R01.ledger) | applied | Nine places. In the statements of L18, L19, L20, L21 and L23, "(\cref{res:P6.S9.R01})" became "(GlobalTheory.NormSum.Inp; see res:P6.S9.R01.ledger)". The proofs at lines 232, 345 and 597 now cite `inp_all`. The L4 ledger now says that the inputs are proved in the formalization and that the paper reproduces only the parts used in P6 S9, with the exceptions listed in R01.ledger; this makes visible an open item that the old sentence hid. The Lean hypothesis `∀ D, Inp D` was checked in `botExT_holds`. |
| P13_S5_c | P6_S9_c (pass 2) | (Q11) without the first-occurrence non-vanishing, via exists_bottomTri, R06 (a) and (F2), as in P6.S9.R07.L3 | needs a writer | This route needs a grid choice with numbers in sigma_0(L), whereas (Q11) as stated holds "for every standard Weil datum". Using it would mean restructuring the proofs of L19 (Q11) and (Q3). It also rests on res:P6.S7.R06 (a), whose stage inputs (S1)–(S4) are open in res:P6.S7.R06.ledger (1), so no open item would close. Entry points: `GlobalTheory.SqTop.triEx_holds_alt`, `GlobalTheory.RowTest.exists_bottomTri`, `GlobalTheory.ConstRatio.Factor.isConst`. |
| P13_S5_c | P13_S5_b (pass 2) | toricSum_eq is now proved as res:P13.S5.R06.L4 | applied | The proof of L16 (a) now cites R06.L4 with Q empty (then c = f_G and the product is empty). In the L4 ledger the name is no longer listed as not reconstructed. |
| P13_S5_c | P14_S7_a (pass 2) | the passage is proved in full in res:P14.S7.R06a.L1 | applied | `rem:P13.S5.R11.L3.ledger` now says so, and "not reconstructed in this paper" became "in this section". `rowsHold0` (read with src) applies the same two declarations that L12 and L14 follow. |
| P13_S6 | P14_S7_b (pass 1) | cite R08.L1 for (adm11) from (R34); (T1) and (T2) come from R07a, R07a.Ledger and R07d (b) | applied | In R06 (c): "...from which it is proved in res:P14.S7.R08.L1". In R07.rem: (T1) and (T2) now point to R07a, R07a.Ledger and R07d (b), and (T7) points to R08.L1. Checked against P14_S7_b as it stands now. |
| P13_S6 | P14_S7_b (pass 2) | same, R07d (b) now proved | applied | Same edit as the previous row. |

Totals over the 29 requests: 9 applied, 13 already satisfied or obsolete, 2 need a writer, 5 not for this file.

## CHANGED RESULTS

In all five lemmas only the citation attached to the hypothesis "the CM-theta inputs" changed. The hypothesis itself is unchanged; the Lean statements take `∀ D, GlobalTheory.NormSum.Inp D` as a hypothesis (checked in `botExT_holds` and `bottomPairsExistEveryTuple_of_cmThetaHypotheses`).
- res:P13.S5.R11.L18: the citation res:P6.S9.R01 became GlobalTheory.NormSum.Inp plus res:P6.S9.R01.ledger.
- res:P13.S5.R11.L19: the same citation change.
- res:P13.S5.R11.L20: the same citation change.
- res:P13.S5.R11.L21: the same citation change. I also added `\sloppy` after the origin mark, a layout fix for a 39pt overfull box.
- res:P13.S5.R11.L23: the same citation change.

`res:P13.S6.R06` is a remark. Its item (c) gained a pointer to res:P14.S7.R08.L1, and no mathematical statement changed.

## LEFT FOR THE CHIEF EDITOR

1. **Notation of index objects across P13_S4_d, e and h.** The same components carry different symbols in the three files:

   | component | P13_S4_e | P13_S4_h | P13_S4_d |
   |---|---|---|---|
   | representation | rho_j | varrho_j | — |
   | subspace | V°_j | V^0_j | — |
   | rank | n_Z(j) | z_j | — |
   | exponents | E_{v,j} | sans-serif E_{v,j} | E^O_v(j) |
   | numbers | k^O, m^O, f^O | hats | k^O, m^O |

   Separately, d cites res:P13.S4.R08.D1, which is printed later in h (a forward reference). Requested by P13_S4_h.
2. **The symbol h_0.** It has three meanings in the paper:
   - 2 ceil(x^{c_h}) = eta_sz/m in P0 and P16;
   - the Hodge exponent in Appendix C;
   - floor(h)_+ in P13_S4_f and P13_S4_g.

   A joint renaming in f and g, for example to h_floor, was requested by P13_S4_g.
3. **Order of R23 and R43.** R23 (P13_S4_b) cites R43 (a) (P13_S4_j), which is printed later. R43 uses nothing of R15 to R23. Either move R43 or keep the forward reference.
4. **Wording: "value character" or "valuation character".** P13_S5_c says "value character" (Convention (V4), L15 and L16) for the notion that P13_S5_a and b call "valuation character" (res:P13.S5.R05.D2 (c)). They should be aligned. I did not change this, because it was not requested and P13_S5_a is outside this job's requests.
5. **Existence of bottom triangles.** The proof of res:P6.S9.R07.L3 now sketches why a bottom triangle exists (standard spaces, Weil representations, vacua; formalized as `GlobalTheory.RowTest.exists_bottomTri`). Item (3) (vi) of rem:P13.S5.R06.ledger (P13_S5_b) still lists `exists_bottomTri` as not reconstructed, and the proof of L19 in P13_S5_c cites it only at Lean level. Whether to cite P6.S9.R07.L3 there should be decided together with the "needs a writer" item on (Q11).
6. **No definition unit for the CM-theta inputs.** The paper never prints them as a definition: P6_S7_a refers to "the properties ... listed in res:P6.S9.R01.ledger", and P13_S5_c now cites the Lean structure `GlobalTheory.NormSum.Inp` together with that ledger. A definition unit listing the fields of `Inp` (22 fields according to the P6_S9_a request) would make the hypothesis of L18 to L23 self-contained. That needs a writer.
7. **Two "needs a writer" items.** The grid-data existence lemma (P6_S9_c, for P13_S5_b or Part VI, Section 7) and the (Q11) route (P6_S9_c, for P13_S5_c) are described in the REQUESTS table with their Lean entry points.
