# Appendix A.1: finish for the joint release (Part 0, Part I, Appendix A.1), 2026-11-26

File edited: `sections/P15_S1.tex` (and a section "FINISH FOR THE JOINT RELEASE" appended to `sections/P15_S1.evidence.md`).
Copies of both files as they stood before this pass: `build/scratch_appendix_finish/before/`. No other file was edited; no label, part letter,
entry title, origin mark or Lean line was changed; no label was added or removed.

Sources of the task: `reviews/revision2_P0.md`, section 5 ("Notes for the appendix editor", items 1 to 7 and the list of status sentences) and
section 2 (clarity notes 3, 18, 19, 20, 25, 26, 27, 39, 40, 41, 42, read in full).

How a point was checked: **Lean** = the declaration was read in this pass with `analysis/rhq.py src` or `sig`; **printed** = the printed
statement or proof named was read in this pass; **grep** = a search over `paper/tex/sections/*.tex` in this pass (two throw-away scripts in the session scratchpad
`C:/Users/USER/AppData/Local/Temp/claude/19520545cfc57f68/eae8672f-a385-4d85-9865-f99c16ffd6aa/scratchpad/`, `cites.py`: every `\cref` to
`res:A.1.*` with the text after it, and `encl.py`: the last label before a given line, i.e. the labelled result that contains it);
**aux** = the label was found in `build/Part0_I_test3/main.aux`, the joint build of the nine files made earlier the same day.

## 1. Status sentences (5 changed)

1. Opening paragraph, first sentence.
   - Before: "This section states, in the form used, the classical facts on Dirichlet $L$-functions and on primes that enter Parts~I and~II of the full paper; it is the first section of Appendix~A of the full paper, and the only one contained in the present document."
   - After: "This section states, in the form used, the classical facts on Dirichlet $L$-functions and on primes that enter Part~I, which is contained in the present document, and Part~II of the full paper; it is the first section of Appendix~A of the full paper, and the only one contained in the present document."
   - Check: the joint PDF is built from P0_S1, P0_S2_a, P0_S2_b, P1_S1 to P1_S5, P15_S1 (`revision2_P0.md`, section 6; aux: the five sections of Part I are 3 to 7, A.1 is 8). The clause on Appendix A is unchanged and still true.

2. Opening paragraph, third sentence.
   - Before: "In the Parts of the full paper that were written when this document was prepared they are used as follows: \cref{res:A.1.1} in the corollary of the Introduction (\cref{res:P0.S1.R02}), in Part~I, Sections~1 and~2, and in Part~II, Section~2; \cref{res:A.1.2} in Part~I, Section~2, and in Part~II, Sections~2 and~3; \cref{res:A.1.3} in Part~I, Section~2."
   - After: "In the present document and in the other Parts of the full paper that were written when this document was prepared they are used as follows: \cref{res:A.1.1} in Part~0 (the conventions \cref{res:P0.S2.R01}, the corollary of the Introduction, \cref{res:P0.S1.R02}, and the proof of \cref{res:P0.S1.R10}), in Part~I, Sections~1, 2 and~4, and in Part~II, Section~2; \cref{res:A.1.2} in Part~I, Section~2, and in Part~II, Sections~2 and~3; \cref{res:A.1.3} in Part~I, Section~2."
   - Check (grep): A.1.1 is cited in P0_S1 l. 35 (proof of P0.S1.R02, parts (a) to (f)), P0_S1 l. 378 (Step 7 of the proof of P0.S1.R10), P0_S2_a l. 15 (P0.S2.R01 (2)); P1_S1 (six places), P1_S2 l. 319 (part (g)), P1_S4 l. 333 (part (g), in the proof of P1.S4.R09: "this is the constant of A.1.1 (g)"); P2_S2_a l. 340, 357. The old list lacked P0.S2.R01, P0.S1.R10 and Part I, Section 4. A.1.2: P1_S2 only in Part I; P2_S2_a, P2_S3_b. A.1.3: P1_S2 l. 351 only. Unchanged sentences checked at the same time: A.1.4 in P1_S4, P2_S3_a, P3_S4_c (true); A.1.6 in P1_S1 to P1_S4 (true).

3. Proof of A.1.4, first paragraph.
   - Before: "(a), (b) and (c) are proved in full in Part~I, Section~4, of the full paper, in its lemma on the Chebyshev and Mertens bounds with explicit constants (\cref{res:P1.S4.R08}); the arguments are as follows."
   - After: "(a), (b) and (c) are proved in full in Part~I, Section~4, in its lemma on the Chebyshev and Mertens bounds with explicit constants (\cref{res:P1.S4.R08}); the arguments are as follows."
   - Check (printed): P1.S4.R08 (`P1_S4.tex` l. 270 to 290) states (i), (ii) in the form of A.1.4 (b), (c), proves the primorial bound in Steps 1 and 2, and says "we prove them in full". aux: `res:P1.S4.R08` = Lemma 6.8.

4. Remark `rem:A15-compare`, first sentence.
   - Before: "No proof in this document uses \cref{res:A.1.5}, and none in the Parts of the full paper written so far: it is cited there in remarks of comparison only."
   - After: "No proof in this document or in the other Parts of the full paper written so far uses \cref{res:A.1.5}: it is cited only in remarks, in Part~0 (\cref{res:P0.S1.R12}) and, for comparison, in Part~I (\cref{rem:P1S3-landau})."
   - Check (grep): outside P15_S1, `res:A.1.5` occurs only in P0_S1 l. 473, 476, 479, 495, all inside the remark P0.S1.R12 (l. 437; no other label between l. 437 and l. 500), and in P1_S3 l. 555, inside `rem:P1S3-landau`, which calls P1.S3.R13 "a windowed form of Landau's theorem ... (A.1.5)" and ends "This comparison is not used in any proof". aux: both labels exist (Remark 1.15, Remark 5.15).

5. Remark `rem:A15-compare`, third sentence.
   - Before: "The windowed criterion of Part~I of the full paper (its abstract form ..."
   - After: "The windowed criterion of Part~I (its abstract form ..."
   - Check: the rest of the sentence is unchanged; P1_S3 cites A.1.5 in the remark only (grep), so "its proof does not use A.1.5" stays true.

Left as they are: "it is the first section of Appendix~A of the full paper, and the only one contained in the present document" (true); the sentences on Part II and Part III; "The books cited in this section and in Part~I", "What Part~I uses ...", the Lean lines "at the places of Part~I concerned" (all true with Part I in the document). Part I's sections are named by their own numbers ("Part~I, Section~4"), as Part 0 does ("Part~I, \S4"); in the joint PDF they print as Sections 3 to 7 (see section 6, item 1).

## 2. Agreement edit (1 sentence)

6. Opening paragraph, last sentence.
   - Before: "... textbook theorems that Part~I cites: \cref{res:A.1.6} in its Sections~1 to~4, and \cref{res:A.1.7} in its Section~5."
   - After: "... textbook theorems that Part~I cites: \cref{res:A.1.6} in its Sections~1 to~4, and \cref{res:A.1.7} in its Section~5; Part~0 cites \cref{res:A.1.7} in \cref{res:P0.S2.R04b,res:P0.S2.R04g}."
   - Check (grep + encl.py): P0_S2_a l. 250 is item (S7) of P0.S2.R04b; P0_S2_b l. 287 is item (V2) of P0.S2.R04g. aux: both labels exist (Definitions 2.7, 2.14).

## 3. Clarifications (5 added)

7. A.1.1 (b), uniqueness [note 18; appendix note 1]. One clause at the end of the item.
   - Before: "... and to a meromorphic function on $\C$ whose only pole is a simple pole at $s=1$ if $\chi$ is principal."
   - After: "... if $\chi$ is principal; the continuation is unique, by the identity theorem \textup{(}\cref{res:A.1.6}~\textup{(h))} on the connected open set $\C$, respectively $\C\setminus\{1\}$."
   - Check (printed): A.1.6 (h), last sentence: two holomorphic functions on a connected open D that agree on a non-empty open subset of D agree on D; here D = C or C \ {1}, and {Re s > 1} is a non-empty open subset of both. The same argument is printed in the proof of A.1.3 and in the remark after P1.S1.R02 (`P1_S1.tex` l. 38). Lean: no declaration (classical input; the Lean line of A.1.1 names none for (b)). No logical cycle: A.1.6 (h) uses nothing from A.1.1.

8. A.1.1 (d), the exception set [note 42; appendix note 3]. One sentence after the display.
   - Added: "The excluded points are the poles of two factors of the right-hand side, of $\zeta(s)$ at $s=1$ and of $\Gamma(s)$ at $s=0,-1,-2,\dots$ \textup{(}by \textup{(c))}; on the rest of $\C$ both sides are holomorphic."
   - Check (Lean): `Formalism.VW.rh_of_right` (src read, l. 18 to 28): the library theorem `riemannZeta_one_sub` is applied as `riemannZeta_one_sub hnat h1` with `hnat : ∀ n : ℕ, (1 - s) ≠ -(n : ℂ)` and `h1 : (1 - s) ≠ 1`, i.e. at a point s' with s' ∉ {0, -1, -2, ...} and s' ≠ 1: exactly the printed exception set. (The statement of the library theorem itself is INFERRED from this call; Mathlib is not on this machine.) Printed: (c) gives the poles of Gamma exactly at 0, -1, -2, ...; (b) gives the only pole of zeta at 1; zeta(1-s) has its only pole at s = 0, which is excluded; (2 pi)^{-s} and cos are entire. The proof of P1.S1.R05 (`P1_S1.tex` l. 97) gives the same reason ("both sides are holomorphic near s', because 1-s' != 1, s' is not a pole of Gamma and s' != 1").

9. A.1.1 (d), the zeros of the cosine [note 40; appendix note 4]. One sentence after the preceding one.
   - Added: "The factor $\cos(\pi s/2)$ vanishes exactly at the odd integers \textup{(}see the proof of \cref{res:P1.S1.R05}\textup{)}."
   - Check (printed): proof of P1.S1.R05 (`P1_S1.tex` l. 109): cos z = 0 if and only if e^{2iz} = -1, if and only if z = (2l+1) pi/2 with l an integer; with z = pi s/2 this is s = 2l+1. Lean: `rh_of_right` l. 35 to 36 uses `Complex.cos_eq_zero_iff` and obtains `π(1-s)/2 = (2k+1)π/2` for an integer k. aux: `res:P1.S1.R05` = Proposition 3.4. No logical cycle: the cosine fact is not used in A.1, and its proof in P1.S1.R05 is elementary.

10. A.1.1 (f), the exception set [note 42; appendix note 3]. One sentence at the end of the item.
   - Added: "The point $s=1$ is excluded for principal $\phi$ because it is then a pole of both sides: $\chi$ is principal too, and by \textup{(b)} $L(\cdot,\chi)$ and $L(\cdot,\phi)$ have a pole at $1$, where the product does not vanish."
   - Check (Lean): `UpperTheory.Top.imprimitive` (src read, l. 11 to 18): `DirichletCharacter.LFunction_changeLevel χ.conductor_dvd_level χ.primitiveCharacter hχ'` with `hχ' : χ.primitiveCharacter ≠ 1 ∨ s ≠ 1`, a hypothesis on the character of the smaller level, which is phi in (f). Mathematics: if phi modulo M is principal and M | N, then for gcd(l, N) = 1 also gcd(l, M) = 1, so chi(l) = phi(l) = 1, and chi(l) = 0 otherwise (definition of the induced character, P1.S1.R02 (2)); so chi is principal. By (b) both L-functions have a simple pole at 1, and the product does not vanish at s = 1 by the last assertion of (f) (Re 1 > 0). Hence both sides of (eq:A11-level) have a pole at 1.

11. A.1.5, origin mark [note 3; appendix note 6]. One sentence between the Lean line and the proof (the position of the note after A.1.4); the statement of A.1.5 and the mark are unchanged.
   - Added: "\noindent The mark \Origin{R} applies to part~(a) only: the statement of part~(b) is also the formal one, and its proof follows the formalization, as is said at the head of the proof."
   - Check (printed): head of the proof of A.1.5 (unchanged): "Both statements are those of the formalization. The proof of (a) printed here is a reduction ...; The proof of (b) follows the formalization." Definition of the mark R in P0.S1.R12 (b): "the statement is the formal one, but the proof printed is a reduction to a cited theorem, written for this exposition and not formalized". Lean: `Formalism.HC.Landau.landau_entire` (sig read) has exactly the hypotheses and the conclusion of part (b) (P entire, non-zero on Re s >= 1, AP P a b 1 = 0, H measurable and non-negative on [1, inf), integrability for sigma > 1, the Mellin identity with C/(s - theta), 0 < theta < 1; conclusion P s != 0 for theta < Re s). P0.S1.R12 (b) says "in A.1.5 the mark applies to part (a) only, the proof of part (b) following the formalization, as is said there": now said at the mark as well.

## 4. Proposals left out, by instruction

- A.1.1 (b): convergence of the series for Re s > 0 for a non-principal character, and the alternating series for zeta (notes 19, 26, 39; appendix note 2): need a source; used nowhere in Part 0 or Part I.
- Remarks on the symmetry of zeros after A.1.1 (e) and at A.1.3 (notes 27, 41; appendix note 5).

## 5. Agreement with Part 0 (task item 3), read in place

| Place in Part 0 | Cites | Present in A.1 | Reads correctly |
|---|---|---|---|
| Proof of P0.S1.R02 (`P0_S1.tex` l. 35) | A.1.1 (a), (b) (primitive chi^*, continuation) | (a), (b) | yes |
| same | A.1.2 (named as not needed) | A.1.2 | yes |
| same, (a) | A.1.1 (f): induced by chi^*, (chi^* != 1 or s != 1) | (f): phi induces chi, phi not principal or s != 1; chi^* principal iff chi^* = 1, by (a) | yes |
| same, (b) | A.1.1 (e), divided by N^{(1-s+kappa)/2} | (e) | yes (exponents: (1-s+kappa)/2 - (1-s+kappa)/2 = 0 on the left, (s+kappa)/2 - (1-s+kappa)/2 = s - 1/2 on the right) |
| same, (c) | A.1.1 (c), (d): the asymmetric equation off {1, 0, -1, ...}, Gamma has no zeros, zeta(0) = -1/2 | (c), (d) | yes; the new sentences of (d) agree with the pointer of Part 0 to P1.S1.R05 for the cosine |
| P0.S1.R10, Step 7 (`P0_S1.tex` l. 378) | A.1.1 (no letter; change of level) | (f) | yes |
| P0.S2.R01 (2) (`P0_S2_a.tex` l. 15) | A.1.1 (b) "where the sources are named; Davenport, Chapters 8 and 9, treats primitive chi" | proof of (b): Apostol, Chapter 12, for every chi; Davenport, Chapters 8 and 9, for primitive chi | yes (proof of (b) unchanged); "the meromorphic continuation" is now backed by the uniqueness clause |
| P0.S2.R04b (S7) (`P0_S2_a.tex` l. 250) | A.1.7 (f), "which applies because d = 7 (mod 16)" | (f): d prime, d = 7 (mod 8) | yes (7 mod 16 implies 7 mod 8) |
| P0.S2.R04g (V2) (`P0_S2_b.tex` l. 287) | A.1.7 (Kronecker symbol; value 1 at p = 2 as -d = 1 mod 8) | preamble of A.1.7: (z/2) = 1 for z = +-1 (mod 8) | yes |
| P0.S1.R12 (b), (c), (d), (e) | A.1.5; A.1.1 to A.1.4, A.1.6, A.1.7; A.1.1 (g) | all present | yes |

No part letter of A.1.1 or A.1.7 changed, so none of these places has to follow.

## 6. Build

`python build_section.py sections/P15_S1.tex --name P15_S1_finish`:

```
OK  P15_S1_finish  pages=12
  undefined references (expected for other sections): 15 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 4pt)
```

The 15 undefined references (13 labels) are all to other files: rem:P1S3-landau, res:P0.S1.R02, R04, R10, R12, res:P0.S2.R01 (x2),
R04b, R04g, res:P1.S1.R05, res:P1.S2.R10, res:P1.S3.R13 (x2), R16, res:P1.S4.R08. Each of the 13 was found in the joint `main.aux` (aux). The new
ones are R10, R12, R04b, R04g, P1.S1.R05, rem:P1S3-landau. The new sentences were read in the text extracted from the PDF (`pdftotext`).
No joint build was made in this pass.

Open:
1. Part I's sections are cited by their own numbers ("Part I, Sections 1, 2 and 4"; "Part I, Section 4"), as everywhere in Part 0; in the joint PDF they print as
   Sections 3 to 7, and the section headings of Part I do not say "Part I". This needs one sentence in the front matter or a change of the build, not of this file.
2. The statements of the library theorems `riemannZeta_one_sub` and `DirichletCharacter.LFunction_changeLevel` are known from their call sites only (INFERRED).

ENTRIES WHOSE STATEMENT CHANGED: res:A.1.1 (parts (b), (d), (f): one clause, two sentences, one sentence; no change of the mathematical content), rem:A15-compare (remark text: two status sentences).

Not changed in their statements: res:A.1.2, res:A.1.3, res:A.1.4 (proof: one status clause), res:A.1.5 (one note sentence after its Lean line, outside the statement), res:A.1.6, res:A.1.7. Unnumbered text changed: the opening paragraph of the section (three sentences).
