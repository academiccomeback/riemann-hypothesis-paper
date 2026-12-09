# Second release of Part 0: revision of 2026-11-26

Files edited: `sections/P0_S1.tex`, `P0_S2_a.tex`, `P0_S2_b.tex` and their three evidence files (a section "SECOND RELEASE" appended to each).
Nothing else was changed: `front_part0.tex`, the files of Part I and `P15_S1.tex` were not edited. Copies of the six files as they stood before this
revision are in `build/scratch_revision2_P0/before/`. Every replacement, with the old and the new text in full, is in
`build/scratch_revision2_P0/edits.log` (and `edits.json`); the scripts are in `build/scratch_revision2_P0/scripts/` (`apply_edits.py`, 71 replacements,
each anchor found exactly once; `patch2.py` to `patch4.py`, three repairs after the builds; `changed_results.py`).

How a point was checked: **Lean** = the declaration was read in this pass with `rhq.py` / `rhx.py`; **Part I** = compared with the present text of
`P1_S1.tex` to `P1_S5.tex`; **Part II / XIV** = one statement read in `P2_S1_a.tex`, `P2_S3_b.tex`, `P14_S6.tex`; **A.1** = `P15_S1.tex`; **local** = a file
of the project was read or built. No network was used. The PDF was not looked at; the build logs and the generated bodies were read.

Counts: 12 items of "REQUIRED OF PART 0", all applied (4 with a changed wording, said below; the front page, part of R0-9, not touched, by
instruction). 42 clarity notes: 27 applied (2 of them in part), 8 dismissed, 7 passed to the appendix editor. 21 status sentences changed.
10 numbered results have a changed statement (section "CHANGED RESULTS"). No label, origin mark or Lean line was changed; one label was added.

## 1. TASK A: agreement with Part I

### 1.1 The twelve items of `closure_P1.md`, section 2

| Item | What | Checked against | Done |
|---|---|---|---|
| R0-1 (a) | Frame in the paragraph before Theorem B: tuple `(pg, n, A, h, a_0)`, `A_0 = Z a_0`, sign group `G^x` | Lean `Formalism.HC.Frame` (fields e, ord, grp, h0, projection_surjective, gen0, injectivity on multiples of gen0), `Frame.GG`; P0.S2.R02 (2); P1.S5.R09 (a), (b) | applied; "a surjection h" written "a surjective homomorphism h" as in P0.S2.R02 |
| R0-1 (b) | Raw host: a number field, Galois over Q, with an embedding; CM is not an axiom | Lean `Formalism.HC.HostRaw` field by field (hyp = `HostHyp`: q, d prime, q = 3 mod 8, d = 7 mod 16, Jacobi symbol 1; two_le_e; QS_pos; tower_dvd; QS_coprime; QS_split; E, galois, gal; sqd, sqd_sq, gal_sqd with the second sign coordinate; cycEmb; art, art_spec, art_neg_one, art_h, art_d, art_q); P1.S5.R09 (c); P2.S1.R05 (d) (E is CM) | applied. Changed wording: the reference to Part II is a bare `\cref` (the build prints "Part II (Proposition ...)", so "proved in Part II (\cref...)" would print the Part twice); "E contains K_d" is written "the element of square -d generates a subfield of E isomorphic to K_d" |
| R0-1 (c) | `G` -> `G^\times` for the sign group | local: all occurrences in `P0_S1.tex` (frame paragraph 6 places, (H2), (H3), (H5), the count of (H5), (Z3), proof of Theorem B 2 places); none in `P0_S2_a.tex`, `P0_S2_b.tex` | applied at 13 places; a search for a remaining sign group `G` finds only the new sentence on Part I's additive group |
| R0-1 (d) | New sentence: Part I works in `G = (Z/2Z)^2 x A`; what the isomorphism of P1.S5.R09 (e) carries to what | Part I: P1.S5.R09 (e) (1), its closing paragraph, P1.S5.R11, R12 (iii), the comparison after R15 (beta = phi o varpi) | applied; `art(-1)` and the element `c` added to the list (P1.S5.R09 (R5) (b) and (e) (1)) |
| R0-1 (e) | Theorem B: `\mathcal H`, frame `(pg, n, A, h, a_0)` | Part I P1.S5.R15 | applied |
| R0-2 | Lift index `1 <= j <= m` (4 places) | Lean `Deduction.CH.gapA`, `SizesA`: the index is `Fin m` (0 to m-1 in the formalization); P0.S2.R01a (v), P0.S2.R02 and Part I write 1 to m | applied (a renaming of a bound index; the formal index set and the printed one have m elements) |
| R0-3 | The count is `A_N` of P1.S4.R03 with `N = N_A`; the term at d; "i odd" | Lean `characterSumData.ASK`, `askP`, `askD` (N is an argument; the d-term is `log d * askD`); P1.S4.R03 and the note after it; P1.S5.R09 (f); `rem:P1.S5.chid` | applied. Changed wording: the weight is written `w o varpi^{-1}` (Part 0's `w` lives on the places of `G^x`), and the d-term is described without repeating its arguments (an overfull line otherwise) |
| R0-4 | Two lists called (Z) | P0.S2.R04c; P1.S5 (notation before R04, comparison after R15) | applied in the remark before the table; one sentence on "inert" added there (R0-11) |
| R0-5 | Text after Theorem B | Part I P1.S5.R15 (every level; raw hosts with (D1), (D2); x_1 explicit, independent of c); P2.S1.R05 (a), R06 (i) (read) | applied. Changed wording: says that (D1), (D2) for every raw host are proved outside this document; bare `\cref` for Part II |
| R0-6 | "Borel measurable" | Lean `Deduction.PoleData.meas : Measurable g` for `g : R -> R` | applied |
| R0-7 | P0.S2.R01 (3): the statement for primitive characters is HP_prim | Lean `Formalism.HC.ZeroFreeAll`, `UpperTheory.EveryCharacter`, `UpperTheory.Top.imprimitive : ZeroFreeAll -> ...`; P1.S1.R02, R04 (b) | applied. Changed wording: R04 (b) gives "HP_prim implies HP" only, so the text says "it implies the Main Theorem (R04 (b)) and is therefore equivalent to it" (the converse is a special case); one sentence on the name "generalised Riemann hypothesis" (note 1 of task B) |
| R0-8 (recommended) | Proof of P0.S1.R02: `kappa_chi`, `\widehat L`, `rn(chi)` | A.1.1 (e): dividing its equation by `N^{(1-s+kappa)/2}` gives `\widehat L(1-s, chi-bar) = rn(chi) N^{s-1/2} \widehat L(s, chi)` (computed in this pass); P1.S1.R06 (b) uses the same notation | applied; the mathematics of the proof is unchanged |
| R0-9 | Sentences true only without Part I | each read in place (section 3 below) | applied to the three files; `front_part0.tex` not touched |
| R0-10 (recommended) | Pointers to A.1.7 | A.1.7 (definition of the Kronecker symbol at 2; part (f)) | applied in (S7) and (V2); a third pointer at the main term before Theorem B |
| R0-11 | "inert" in P0.S2.R03 (a7) | (a7) itself; `rem:P1.S5.chid` | applied |
| R0-12 | P0.S2.R03 (a1): the axioms of a raw host are (R1) to (R5) of P1.S5.R09 | Lean `Formalism.BasicNotions.Host ... extends Formalism.HC.HostAx` (a host over ranks contains a raw host); P1.S5.R09 (c) | applied; "the compatibility axioms of Part II" is no longer said of the raw-host axioms |

None of the twelve items was found mistaken.

### 1.2 Agreement, read on both sides after the edits

| Object | Part 0 | Part I | Result |
|---|---|---|---|
| lambda-windows | P0.S1.R03 (4): for every real Y_0 there is Y >= max(Y_0, 1) with [Y, Y^lambda] in S | P1.S3.R16, first paragraph: the same words; both note the formal definition (Y >= Y_0 only). Lean `Formalism.HC.HasWindows` | agree exactly |
| Theorem A | P0.S1.R04: psi primitive, lambda > 1, 0 < theta < 1, the set {x > 1 : G_psi(x) <= x^theta} | P1.S3.R16 (c): the same hypotheses and set; conclusion with "(xi != 1 or s != 1)" where Part 0 has "(and s != 1 if xi = 1)". Lean `Level.FormBAt`, `FormB` (the set over all real x) | agree exactly; the proof note of Part 0 now cites R16 (c) and (b) |
| Theorem B | P0.S1.R05 with its preamble | P1.S5.R15, cyclic case | agree: hypotheses eps > 0, c >= 0, C real, x >= x_1; (H) with constant C; (Z1) to (Z5) = five scalar conditions, (Size), (Thin), (Cost), (Rest), compared term by term; the gap bound on A_0; conclusion `G_psi(x) <= x^{1/2+(c+3)eps} + 4o x^{1/2+eps} <= x^{1/2+(c+4)eps}`. Declared differences (comparison after R15 and, now, the text after P0.S1.R05): Part I states every level, raw hosts with (D1), (D2), additive notation, x_1 with three arguments, N and theta for N_A and the constant of (Z3), C_L for C |
| Detector | P0.S1.R03 (1) to (3) | P1.S2.R01, R02 (4) | agree (Lean `Formalism.Sz`, `Gz`, `Level.Gm`, `Level.cyc`) |
| Inert count, d-term | paragraph before Theorem B | P1.S4.R03 (a) | agree after R0-3: same truncation, same inner condition (note after P1.S4.R03), same d-term |
| Main term | `a'(log a' - 1 - gamma + L'/L(1, chi_d) - mean of log w)`, 0 at a' = 0 | P1.S4.R03 (b) with `l(phi_C)`; `rem:P1.S5.chid` identifies it | agree |
| Gap, bracket | sum over t in T and 1 <= j <= m; bracket with n = order of A | P1.S4.R03 (d); P1.S5.R07 | agree after R0-2 |
| Host conditions | (H1) to (H5) for characters of `G^x` | P1.S5.R13 (H1) to (H5); (H4) through P1.S5.R05 (ii). Lean `Formalism.HC.EAtH` | agree |
| Notion of host | frame, sign group, raw host, places, tau_1, tau_2, iota_d, place map, thick places | P1.S5.R09 (a) to (e), P1.S5.R01 (a) | agree after R0-1; P0.S2.R03 (a1) now names (R1) to (R5) |
| Numbering of the end results | Main Theorem; corollary (i), (ii), (iii); "five end results" | P1.S1, paragraph after R02: HP = Main Theorem, RH, GRH, GRH_prim = (i), (ii), (iii) | agree; nothing to change |

Two further adjustments made for this agreement, not in the list of the closing editor: the pointer for the conditions (Z) before Theorem B now names
P1.S5.R01, R07 and the paragraph before R04 (it named R01 only); P0.S2.R03 (a6) says that Part I, like Section 1, takes the thick set as a subset of A_0;
and the table of symbols has a row for `G^x`.

## 2. TASK B: the clarity notes

Source: `paper/HANDOFF.md`, nine passages beginning "PAPER TO-DOS" (lines 144, 149, 239, 240, 242, 243, 249, 250, 252). Lines 172 and 177 contain the
words too, but are plans that refer to the lists ("the ten ... passages", "the nine ... entries"); a tenth list was not found. Duplicates are merged;
the lines of origin are in brackets.

| # | Note [lines] | Decision | What was done, and the check |
|---|---|---|---|
| 1 | The name "generalised Riemann hypothesis for Dirichlet L-functions" is used for two statements, corollary (ii) and convention (3) [144, 252] | applied | P0.S2.R01 (3) now calls its statement HP_prim (R0-7) and says that the name is used for corollary (ii) only (the statement GRH of P1.S1.R02). Checked: the name occurs nowhere else in Part 0 except in the report of the author's note, and nowhere in Part I |
| 2 | "the eight properties above" cannot be counted [144, 249] | applied | the Master Theorem paragraph of P0.S1.R11 names the eight. Checked against the statement of P14.S6.R08a (`P14_S6.tex`, items (1), (3) to (9)): L_N, L_IRR, rank equality at small level, the division link in the form L^t_DIV, full rank of N_u, L_G, L_S, L_GLOB. The text says of the division link "in the form in which that theorem assumes it"; that form was not unfolded |
| 3 | R12 (b) marks A.1.5 as origin R though part (b) of its proof follows the formalization [144] | applied in R12 (b) | half-sentence: the mark applies to part (a) only (A.1.5, first lines of its proof, say so). The mark itself is in `P15_S1.tex` (section 5) |
| 4 | R12 (c) "no classical theorem is assumed" is a reported check [144] | applied | "which was made by others and was not repeated for this text" |
| 5 | R12 (e) has no line for Theorems C and D [144] | applied without a new analogy | one sentence after the list: no entry for the supply of hosts; the third and fourth entries concern links in the proof of Theorem D (true by P0.S1.R11) |
| 6 | The introduction prints neither the term at d nor the balance identity [144, 249] | applied as pointers | the d-term is P1.S4.R03 (R0-3); the proof note of Theorem B cites the balance identity P1.S4.R07. Not reprinted: Part I is in the same PDF |
| 7 | Proof note of Theorem C: the clause on good pairs "which exist on windows as well" against Part II, Section 3 [144, 249] | applied | replaced by the statement of P2.S3.R09 (read in `P2_S3_b.tex`): good pairs exist for every large Y and are good on [Y, Y^A]. How Part II, Section 5, combines them with the windows was not re-read |
| 8 | "modules" against "Lean files" for the same count [144] | applied | "A module is one Lean file" (new paragraph on terms in R12 (a)) |
| 9 | R12 has no passage on other expositions [149] | dismissed | needs names, titles and addresses checked online (`census/external_adriazola_2026-11-25.md`, item 8, says so); no network in this pass. The front page says that other accounts exist. Open |
| 10 | Tighten R12 (d) on "Theorem D ... proved in Part XIV" [149] | applied | the item now says that the proof of Theorem D depends, through the record, on Theorems K, X and G, whose Parts were not written (true by the dependency diagram of P0.S1.R11) |
| 11 | The residually reducible automorphy input must never be written as a citation (A.12.8) [149] | dismissed for Part 0 | concerns a later appendix section; Part 0 does not mention it |
| 12 | A remark in Part XII on the bound in the direction of Vandiver [149] | dismissed for Part 0 | belongs to Part XII |
| 13 | The byline of the community statement is unresolved [149] | dismissed | cannot be checked without the page; the text keeps "describes itself as a joint statement by the Lean FRO and the Mathlib Initiative". NOT CHECKED |
| 14 | Say what each of the three axioms asserts [239, 252] | applied | one sentence each in R12 (a). Checked against uses in the archive: `propext <iff>` proves an equality of propositions (`Formalism/SharpRestriction/CuspSpanNormBounds/LocalModelPeriodLattices.lean:366`); `Classical.choice (nonempty_...)` gives an element (`.../SubsingletonRankIndicatorIff.lean:592`); `Quot.sound <relation>` proves an equality of classes (`GroundTheory/HeightsAndTheta/Heights/HeightComparison/POrbitConjSumLemmas.lean:228`). The declarations themselves are in Lean's core library, which is not on this machine: NOT CHECKED there |
| 15 | Explain compile, compiled file, export, kernel, comparison mode, challenge file; why the export is identical when one compiled file is not [239, 252] | applied in part | a paragraph "The terms used in these reports", marked as ours. It rests on general knowledge of Lean 4 and on what the two pages say as R12 (a) reports them; the pages were not read again: NOT CHECKED. The reason for the one differing compiled file is not explained: the page gives none beyond non-determinism |
| 16 | Proof of the corollary: it also uses A.1.1 (b) and the inducing primitive character; A.1.2 is not needed [239] | applied | the opening of the proof names the parts of A.1.1 for each fact, and says that A.1.2 is not needed (the proof uses the Main Theorem for Re s > 1/2 only) |
| 17 | No explicit formula for the weighted count; no statement of the equivalence with the (log x)^2 bound [239] | applied in part | see 28. The explicit formula is not used in the proof: dismissed |
| 18 | A.1.1 (b): uniqueness of the continuation [239] | appendix editor | section 5 |
| 19 | No mention of the alternating sum [239] | appendix editor | section 5 (not used by Part 0 or Part I) |
| 20 | The two citations disagree: Davenport, Chapters 8 and 9, against Apostol, Chapter 12 [239] | applied | P0.S2.R01 (2) now cites A.1.1 (b) and says that Davenport treats primitive characters (as the proof of A.1.1 says). The books were not opened |
| 21 | The remark on the second level does not say that the slope of the lattice before dividing is bounded (relation (S6) of P3.S3.R03) [240] | dismissed | an outline ("exact statements in the Parts named"); the addition would need P3.S3.R03, not read in this pass |
| 22 | The proof note of Theorem C gives the rescaling only in symbols [240] | applied | half-sentence in words; checked: x'^{2+8 eps} = x^{2+8 eps} / c_psi turns the condition on c_psi 2^pg into the page condition |
| 23 | A cuspidal representation is one object, not a free choice of local components [240] | applied | one clause after the definition of a local component (true by the definitions printed there) |
| 24 | Theorem V does not say how J and X_0 move as the slack shrinks [240] | applied | "The statement asserts the existence of J and X_0 and gives no bound for them in terms of eps" (true of the printed statement) |
| 25 | Proof of P0.S1.R02 (i): "the cosine vanishes only at odd integers" without a reason [242] | applied | pointer to the proof of P1.S1.R05, where it is proved |
| 26 | A.1.1 (b): convergence for Re s > 0 for a non-principal character [242] | appendix editor | section 5 |
| 27 | Remark after A.1.1 (e): with A.1.3 the zeros of a primitive L-function in the strip are symmetric about the line [242] | appendix editor | section 5 |
| 28 | One sentence on what the Riemann hypothesis means for the count of primes, with Schoenfeld's constant [243, 250] | applied without the constant | last sentences of the new paragraph after P0.S1.R03. Appendix A.1 contains no such statement, so the constant and the range are left out, as instructed. What stands: RH implies a bound C sqrt(t) log^2 t for all large t, with the reference "L. Schoenfeld, Math. Comp. 30 (1976), 337-360". Basis: the record in `HANDOFF.md` (line 243) of a reading of a secondary source on 25 Nov 2026; the bibliographic data are from memory. The text says both, and R12 (d) repeats it. NOT CHECKED against the paper |
| 29 | A label for the paragraph "Dependency diagram" [243] | applied | `\label{par:P0.S1.R11.diagram}`; it resolves to the number of the remark |
| 30 | "less the forced divisibility" does not say from which lattice [249] | dismissed | could not be settled without Part XIII; NOT CHECKED |
| 31 | Theorem D (a): relation between the window set of the tied family and the set of the hosts [249] | applied | one sentence after the theorem: the statement does not say; in the construction the window set is derived from that set (P0.S2.R04, level (7d)) |
| 32 | Why the proof counts with y/n - 1; the ramp sum is the plain count integrated with weight y/t^2 [249] | applied | new paragraph "The sums in terms of the primes" after P0.S1.R03: the identities `S_chi(y) = y int_1^y (sum_{n<=t} Lambda(n) chi(n)) dt/t^2` and `G_zeta(y) = y int_1^y (sum_{n<=t} Lambda(n) - t) dt/t^2 + (1+gamma) y` (verified by hand: y/n - 1 = y int_n^y dt/t^2), and the Mellin transform of a ramp sum (P1.S2.R04; Steps 2 and 4 of the proof of P1.S2.R06, read) |
| 33 | Theorem C's title "ratio 3/2" where a power is meant [249] | applied | title: "hosts exist on 3/2-windows"; P0.S2.R04, level 0: "window exponents" for "window ratios" |
| 34 | Theorem V's two formal derivations are unrelated in the text [249] | applied as a statement of what was not done | "neither was the relation between the two declarations inside the formal proof [traced]". `rhx.py users` shows one user each (`UpperTheory.V.HV.Core.of_four_alt`, `UpperTheory.One.Join.v_window_of_depth_zero_residual_bc_cm`); the chain was not followed |
| 35 | "on windows" in the title of Theorem V [249] | applied | two sentences after the theorem: the windows are the intervals [Y, Y^2] of the statement; it is not a statement about one set with 2-windows |
| 36 | Theorem G, clause (2): "dim x_w = dim y" carries no content [249] | dismissed | it is a clause of the formal statement; whether it is redundant in the formalization was not checked |
| 37 | Nowhere one sentence on what Theorem G is used for [249] | applied | first sentence of the passage "Galois representations": an input of Theorem V and, through the record and Link N, of Theorem D (true by the proof note of Theorem V and by P0.S1.R11) |
| 38 | Why prime powers carry log p in the detector [250] | applied | in the new paragraph after P0.S1.R03: with this weight the Dirichlet series is -L'/L (Step 4 of the proof of P1.S2.R06) |
| 39 | P0.S2.R01 (2): the series converges for Re s > 0 for a non-principal character [250] | dismissed | not used anywhere in Part 0 or Part I; a classical statement that could not be checked against a source here |
| 40 | A.1.1 (d): the cosine factor vanishes only at odd integers [250] | appendix editor | section 5 |
| 41 | A.1.3: for a non-real character the zeros are not symmetric in the imaginary part [250] | appendix editor | section 5 |
| 42 | A.1.1 (d) and (f) state exception sets without the reason [252] | appendix editor | section 5 |

## 3. TASK C: status sentences (before -> after)

`P0_S1.tex`:

1. Opening. "The proofs of the six theorems belong to later Parts of the full paper, which are named at each statement; every notion ..." ->
   "... which are named at each statement; of these Parts, Part I, with the proofs of Theorems A and B, is contained in this document. Every notion ..."
2. "This document consists of Part 0 (the present section and §2) and of Appendix A.1. Parts I to XIV, ..." -> "... of Part 0 (the present section and §2), of Part I and of Appendix A.1. Parts II to XIV, ..."
3. "Accordingly this document contains the statements of the six theorems A, B, C, D, V and G, but not their proofs: what it proves is ..." ->
   "... and, in Part I, the proofs of Theorems A and B (that of Theorem B up to two facts on raw hosts that are proved in Part II; see the paragraph after [Theorem B]), but not the proofs of the other four. What Part 0 proves is ..."
4. Proof of the Main Theorem. "these Parts are not contained in the present document" -> "of these Parts only Part I is contained in the present document"
5. The same. "are proved in Part I of the full paper" -> "are proved in Part I (P1.S3.R16, P1.S5.R15)"
6. After P0.S1.R03. "These are the definitions of Part I, §2, of the full paper" -> "These are the definitions of Part I, §2"
7. Proof of Theorem A. "proved in Part I, §3, of the full paper (P1.S3.R16: the same conclusion for an arbitrary level ...), applied to the cyclic level" ->
   "proved in Part I, §3: the statement is P1.S3.R16 (c), and part (b) there gives the same conclusion for an arbitrary level (...), of which this is the case of the cyclic level"
8. "The objects of Theorem B are defined in Part I, §§4-5, and Part II, §1, of the full paper" -> "... are defined in Part I, §§4-5"
9. After Theorem B. "The statement is complete up to the congruence axioms of a raw host and the term A_d at d, which are those of Part I, §§4-5, of the full paper and are not reproduced here." ->
   "The congruence axioms of a raw host and the term at d of the count are those of Part I (P1.S5.R09, P1.S4.R03). Part I proves the theorem for every level and for raw hosts with the derived facts (D1) and (D2) of P1.S5.R09 (P1.S5.R15); every raw host has these two facts, but this is proved outside this document (P2.S1.R05, P2.S1.R06). The threshold found in Part I is explicit and does not depend on c; the correspondence of the notation is given in the comparison after P1.S5.R15."
10. Proof of Theorem B. "Proved in Part I, §5, of the full paper (P1.S5.R15, Theorem B in the same host form)." -> "Proved in Part I, §5 (P1.S5.R15: Theorem B for an arbitrary level, written in the additive group G)."
11. P0.S1.R11, opening. "none of these Parts is contained in the present document" -> "of these Parts only Part I, which is named only in the first line of the dependency diagram, is contained in the present document"
12. R12 (b). "In the present document the only result of origin R is A.1.5." -> "In the present document the results of origin R are P1.S1.R04, P1.S2.R10, P1.S2.R11, A.1.5; in A.1.5 the mark applies to part (a) only, ..." (the three results of Part I carry the mark R in `P1_S1.tex`, `P1_S2.tex`; no other result of Part I or of A.1 does)
13. R12 (c). "Appendix A.1, on Dirichlet L-functions." -> "Appendix A.1, on Dirichlet L-functions and on the other classical statements that Part I cites."
14. R12 (c). "Part I, as it was written when this document was prepared, cites no other entry of Appendix A, apart from A.1.5, which it cites for comparison only." -> "Part I cites in addition A.1.6, A.1.7 (standard theorems of real and complex analysis; quadratic reciprocity), and A.1.5 for comparison only."
15. R12 (d). After "... the chapters of Davenport's book were confirmed in its second edition." three new sentences: the data of Rudin, Serre, Apostol, the theorem numbers, Titchmarsh's section and the corollary of Montgomery and Vaughan are as recalled (as the opening of A.1 says); Schoenfeld's theorem was read in a secondary source only; for Mathlib the public documentation of November 2026 was read, not the pinned version.
16. R12 (d), list. "The proofs of Theorems A, B, C and D are in Parts I, II and XIV of the full paper, which are written but are not part of this document; the proof of the Main Theorem in this document (P0.S1.R10) is complete given the five theorems." ->
    "The proofs of Theorems A and B are in Part I of this document. Theorem B is proved there for raw hosts with the two derived facts (D1) and (D2) of P1.S5.R09; that every raw host has them is proved in P2.S1.R05, P2.S1.R06, which are not part of this document. The proofs of Theorems C and D are in Parts II and XIV of the full paper, which are written but are not part of this document; the proof of Theorem D given there depends, through the record (P0.S1.R11), on Theorems K, X and G, whose Parts were not yet written. The proof of the Main Theorem in Part 0 (P0.S1.R10) is complete given the five theorems."
17. R12 (f). "The present document consists of Part 0 and Appendix A.1." -> "The present document consists of Part 0, Part I and Appendix A.1."

`P0_S2_a.tex`:

18. Opening. "Parts I to XIV and the appendices other than Appendix A.1 are not contained in the present document" -> "Parts II to XIV and ..."
19. P0.S2.R01 (3). "(this is the terminology of Part I of the full paper, ...)" -> "(this is the terminology of Part I, ...)"
20. P0.S2.R01 (3). "(Part I of the full paper attaches positive weights ...)" -> "(Part I attaches positive weights ...)"

`P0_S2_b.tex`:

21. P0.S2.R06. "Whether further letters have second meanings in the other Parts was not examined for this document. References to Parts other than Part 0 point to the full paper, ..." ->
    two sentences on the label (Z) and the word inert; "For Part I the letters with a second meaning are listed at the beginning of that Part; for the other Parts this was not examined. References to Parts other than Parts 0 and I point to the full paper, ..."

Left as they are, because still true on 2026-11-26 (`tex/sections` has no file of Parts IV, V, IX, X, XII): the sentences that these Parts "were not yet
written when this document was prepared" (What this document contains; proofs of Theorems V and G; the passage before Theorem G; P0.S1.R11; R12 (d)
and (f)); "The present document contains no Ledger remark" (Part I and A.1 contain none: the word does not occur in their files); the sentences about
Parts II to XIV. One point that the reader of the first release did not have to know is now said three times (sentences 3, 9, 16): this document
proves Theorem B for raw hosts with (D1) and (D2), and the proof that every raw host has them is in Part II.

## 4. CHANGED RESULTS (for the independent re-audit)

Numbered results whose statement text changed (computed unit by unit against the copies in `before/` with `scripts/changed_results.py`):

- `res:P0.S1.R05` (Theorem B): `\mathcal H` for `H`; frame `(pg, n, A, h, a_0)` for `(pg, A, A_0)` with n = order of A; weights indexed by `1 <= j <= m`.
  No change of content. **Its preamble** (unnumbered text "Hosts, the inert-prime count and the gap", which the statement uses) changed: frame and sign
  group `G^x`; the raw host (a number field, Galois, with an embedding; conditions on q, d, Q_S, pg >= 2 written out; CM not an axiom); the dictionary
  sentence to Part I; the count as `A_N` of P1.S4.R03 with `N = N_A`; the d-term; pointer for chi_d; index j; `G^x` in (H2), (H3), (H5), (Z3); the pointer for (Z).
- `res:P0.S1.R07` (Theorem C): title only ("hosts exist on 3/2-windows").
- `res:P0.S1.R11` (remark): one status sentence; the eight properties named; a label for the dependency diagram.
- `res:P0.S1.R12` (remark): (a) a paragraph on the terms of the reports and on the three axioms; (b) the results of origin R; (c) two sentences; (d) three
  sentences on what was not confirmed and the first item of the list; (e) one sentence after the dictionary; (f) one sentence.
- `res:P0.S2.R01`: (2) the citation for the continuation; (3) HP_prim, its relation to the Main Theorem, the name of corollary (ii), and two parentheses.
- `res:P0.S2.R03`: (a1) the axioms of a raw host are (R1) to (R5) of P1.S5.R09; (a6) "and Part I"; (a7) one sentence on the word inert.
- `res:P0.S2.R04`: level 0 (a), "window exponents 2 (Theorem V, intervals [Y, Y^2]) and 3/2 (hosts, 3/2-windows)".
- `res:P0.S2.R04b`: (S7), pointer to A.1.7 (f).
- `res:P0.S2.R04g`: (V2), pointer to A.1.7.
- `res:P0.S2.R06` (remark with the table): the remark, and one new row of the table (`G^x`).

Statements not changed, text after them or proof changed: `res:P0.S1.R01` (proof note, two status clauses); `res:P0.S1.R02` (proof: the parts of A.1.1
named, notation `kappa_chi`, `\widehat L`, `rn(chi)`, pointer for the cosine); `res:P0.S1.R03` (paragraph after it: one status clause; new paragraph
"The sums in terms of the primes"); `res:P0.S1.R04` (text after: "Borel measurable"; proof note); `res:P0.S1.R06` (text after: three sentences; proof
note: one clause); `res:P0.S1.R07` (proof note: two clauses); `res:P0.S1.R08` (text after: one sentence); `res:P0.S1.R09` (passage before it: one
sentence on the use of Theorem G, one clause on local components). Not changed at all: P0.S1.R09.D1 to D3, P0.S1.R10, P0.S2.R01a, R02, R04a, R04c to
R04f, R04g.L1, R04h, R04h.L1, L2, R04i, R04i.rem, R05, R05.rem and the lemmas R04e.L1, R04f.L1.
Lean lines: none changed (38 lines compared). Origin marks: none changed. Labels: none changed; one added (`par:P0.S1.R11.diagram`).

New assertions that the re-audit should read first: (i) the description of a raw host before Theorem B; (ii) the dictionary sentence (what `varpi`
carries to what; `chi_beta = xi_phi`, `G_beta = G_phi` for `phi = beta o varpi^{-1}`); (iii) `A(a', t, w) = A_N(a', t, w o varpi^{-1})`; (iv) the two
integral identities for the ramp sums and the sentence on the Mellin transform; (v) the functional equation in the form
`\widehat L(1-s, chi-bar) = rn(chi) N^{s-1/2} \widehat L(s, chi)`; (vi) the list of the eight properties; (vii) the sentences on the three axioms and
on the terms; (viii) the sentence on Schoenfeld's theorem.

## 5. Notes for the appendix editor (`P15_S1.tex`, not edited here)

Clarity notes of task B that concern entries of Appendix A.1:

1. A.1.1 (b): say that the continuation is unique (identity theorem, A.1.6 (h)). [note 18]
2. A.1.1 (b): whether to add that for a non-principal character the series converges for Re s > 0, and whether to mention the alternating sum for zeta; neither is used by Part 0 or Part I; each needs a source. [19, 26, 39]
3. A.1.1 (d) and (f): the exception sets are stated without their reason: in (d), s = 1 and s = 0, -1, -2, ... are the poles of zeta(s) and of Gamma(s) (both sides are holomorphic elsewhere); in (f), s = 1 for principal phi is the pole of both sides. One clause each. [42]
4. A.1.1 (d): the cosine factor vanishes exactly at the odd integers; the proof of P1.S1.R05 proves this and could be cited. [40]
5. After A.1.1 (e): with A.1.3, the zeros of a primitive L-function in the strip are symmetric about the line Re s = 1/2 (rho -> 1 - rho-bar); and for a non-real character they are not symmetric under conjugation (rho -> rho-bar exchanges chi and chi-bar). Proposed as remarks; not checked here. [27, 41]
6. A.1.5 carries the mark R; its proof says that only part (a) is a reduction and part (b) follows the formalization. Part 0 (R12 (b)) now says so; the entry could say it at the mark. [3]
7. P0.S2.R01 (2) now cites A.1.1 (b) "where the sources are named; Davenport, Chapters 8 and 9, treats primitive chi": keep the proof of A.1.1 (b) in agreement with this. [20]

Status sentences in `P15_S1.tex` that speak of Part I as outside the document (task C, not mine to edit): line 7, "the classical facts ... that enter Parts I and II of the full paper" and "In the Parts of the full paper that were written when this document was prepared" (true, but Part I is now in the document); line 74, "proved in full in Part I, Section 4, of the full paper"; line 123 (`rem:A15-compare`), "The windowed criterion of Part I of the full paper" and "No proof in this document uses A.1.5, and none in the Parts of the full paper written so far".

Part 0 now cites from the appendix: A.1.1 (a) to (f) by part in the proof of P0.S1.R02; A.1.2 (named as not needed); A.1.7 and A.1.7 (f) in P0.S2.R04g (V2), P0.S2.R04b (S7).
If a part letter of A.1.1 or A.1.7 changes, these places must follow.

## 6. Builds

Single builds, `python build_section.py sections/<file>.tex --name <key>_rev2`:

```
OK  P0_S1_rev2    pages=35  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 8pt)
OK  P0_S2_a_rev2  pages=20  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 4pt)
OK  P0_S2_b_rev2  pages=24  undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 10pt)
```

(The undefined references reported by the single builds, 123, 100 and 153, are references to other files, as before.) The first build of `P0_S1` had
two overfull boxes above 10 pt in the new text (a display with two formulas; a formula at the end of a line); both were repaired (`patch2.py`, `patch3.py`).

Joint build, `python build_standalone.py --name Part0_I_test2 --front front_part0.tex --toc --out build/Part0_I_test2.pdf P0_S1 P0_S2_a P0_S2_b P1_S1 P1_S2 P1_S3 P1_S4 P1_S5 P15_S1`:

```
OK  Part0_I_test2  pages=183
  references replaced by words: 122  {'Appendix A': 2, 'Part II': 36, 'Part III': 27, 'Part IV': 1, 'Part IX': 1, 'Part VI': 5, 'Part X': 10, 'Part XI': 1, 'Part XII': 1, 'Part XIII': 1, 'Part XIV': 37}
  still undefined in the PDF: 0 []
  not found in the blueprint: 0 []
  references to labels other than results outside the installment: 0 []
  undefined control sequences: 0 | missing characters: 0 | overfull boxes > 10pt: 14 (max 47pt)
```

183 pages (179 before this revision), no unresolved reference. Five more references are printed as words than before (all to Part II): P2.S1.R05 three
times and P2.S1.R06 twice in the new sentences on (D1), (D2) and on CM, P2.S3.R09 once in the proof note of Theorem C, and one fewer (P2.S1.R01 left
P0.S2.R03 (a1)). The six new sentences were read in the generated body and read correctly. The 14 overfull boxes are the Lean identifiers of Part I, as before.

## 7. Not checked, and open

1. The sentence on Schoenfeld's theorem (note 28): the paper itself and its bibliographic data. The text says so.
2. The paragraph on the terms compile, kernel, compiled file, export, challenge file, comparison mode (note 15) and the declarations of the three axioms in Lean's core library (note 14): written from general knowledge of Lean 4; the two public pages were not read again and the core library is not on this machine. The paragraph is marked as ours.
3. No passage on other expositions (note 9) and the byline of the joint statement (note 13): both need the network.
4. The form L^t_DIV in which the Master Theorem assumes the division link (note 2) was not unfolded; the text does not describe it.
5. Notes 21, 30, 36 were dismissed without reading Parts III, XIII and the formal statement of Theorem G.
6. `front_part0.tex` still says that the proofs of the six theorems are not in the document, gives the installment date 23 November 2026 and three counts for Part 0 alone. It is to be rewritten separately. Numbers this pass can supply: 10 numbered results of Part 0 have a changed statement in this revision.
7. A defect of the published Part 0 that this revision did not touch: where the text has "Part II (\cref{...})" or "Part II, \cref{...}" for a result outside the document, the build prints the Part twice ("By Part II (Part II (Proposition ...)"). In the generated bodies of the joint build: 12 places of the first kind (11 in `P0_S2_a`, 1 in `P0_S2_b`) and 31 of the second (4, 11, 16). The new sentences avoid it. A repair is a matter of the build script or of a pass over these 43 places.
8. Blueprint only, not applied anywhere: the design title of P0.S1.R07 still has "windows of ratio 3/2"; the design entry of P0.S1.R05 has the frame as `(pg, A, A_0)` if it copies the old statement.
9. Lean's `Fin m` indexes the lifts from 0; Part 0 and Part I now both print 1 to m. This is a difference of the name of a bound index and is not recorded anywhere as a difference of packaging.
