# Appendix A.1 brought up to Part I (report for the closing editor)

Date 2026-11-26. File edited: `paper/tex/sections/P15_S1.tex` (with its evidence file `P15_S1.evidence.md`, new section "EXTENSION FOR PART I"). Copies of both files as they were before: `paper/tex/build/scratch_appendix_P1/`. Part I (`P1_S1.tex` to `P1_S5.tex`) was NOT edited. The blueprint was NOT edited.

Build: `python build_section.py sections/P15_S1.tex --name P15_S1`: OK, 10 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 7 undefined references, all to other sections. Test build (scratch only, `scratch_appendix_P1/joint_build.py`): copies of the five Part I files with all 28 insertions of section 2 applied, followed by `P15_S1.tex`: OK, 95 pages, 0 undefined control sequences, 0 multiply defined labels, no undefined reference to a label `res:A.1.*` (14 undefined references, all to other Parts).

WARNING: `P1_S3.tex`, `P1_S4.tex` and `P1_S5.tex` were changed by someone else while this work was done (time stamps 2026-11-26 00:58 to 01:03). The line numbers below are those of the versions present at the end of the work; the anchor texts were checked to occur exactly once in those versions (`scratch_appendix_P1/crefs.py` re-checks them). Use the anchor texts, not the line numbers.

## 1. What was added

Section 7 of `editorial_batch1.md` was checked item by item against the present text of the appendix and of Part I.

1. **A.1.1**: items (i) to (iv) and both normalisations of the functional equations were already present, as (a), (b), (d), (c), (d) and (e), in the forms Part I uses (P1.S1.R02 (2), (3); R04 (a); R05; R06 (a), (b)). Item (v) was missing. ADDED: part **(g)**, "zeta(s) - 1/(s-1) tends to gamma as s -> 1, s != 1, where gamma is Euler's constant, the limit of sum_{l<=M} 1/l - log M", with the references Part I prints at its use (Titchmarsh, 2.1; Montgomery and Vaughan, Corollary 1.16) and the Lean line extended by "for (g) riemannZeta_residue_one, tendsto_riemannZeta_sub_one_div, with the library's definition Real.eulerMascheroniConstant of gamma" (call site `Deduction.poleData_char`, PROOF-READ). Letters (a) to (f), the title and the audited wording are unchanged.
2. **A.1.2**: already stated for every Dirichlet character of any modulus, Re s >= 1, s != 1 if chi principal (so L(1,chi) != 0 is included); the reduction to primitive characters is already in its proof. No change.
3. **A.1.3**: already the form of P1.S2.R10 (a). No change.
4. **A.1.4**: no bare Chebyshev psi in the mathematics (only inside a Lean name); the proof points to res:P1.S4.R08, whose present text cites A.1.4 (a), (b), (c) by letter. No change.
5. **A.1.6 "Standard theorems of real and complex analysis"** (label `res:A.1.6`, origin C), NEW, after Remark `rem:A15-compare`. Parts: (a) monotone convergence; (b) dominated convergence; (c) termwise integration (Rudin 1.38); (d) change of variables y = e^v on an interval (Rudin 7.26); (e) mean value theorem; (f) Taylor's formula with integral remainder for the exponential and the bound |e^w - 1 - w| <= |w|^2 e^{|w|}/2 (verified in two lines, no book reference); (g) Heine-Borel for closed discs; (h) isolated zeros, local factorisation, identity theorem on a connected open set (Rudin 10.18); (i) Riemann's theorem on removable singularities in the form "holomorphic off z_0 and continuous at z_0" (Rudin 10.20, with the reduction); (j) Weierstrass's theorem, with the series form (Rudin 10.28); (k) Cauchy's integral formula for the derivatives on a circle, with its parametrised form (Ahlfors, Ch. 4, Sec. 2.3). Each part states the theorem once, in the form of its uses in Part I (list in section 2). Lean line: the library theorems used by the formal proof at the places concerned, and, for (a), (b), (f), (j), the other route the formalization takes there.
6. **A.1.7 "The law of quadratic reciprocity"** (label `res:A.1.7`, origin C), NEW. Definitions of the Legendre and the Jacobi symbol; (a) the Legendre symbol is a non-principal real Dirichlet character modulo p; (b) first supplement; (c) second supplement; (d) the reciprocity law (Legendre); (e) the form used, (-M'/M) = (M/M') for odd M, M' >= 1 with M' = 3 mod 4 (Jacobi), with its Legendre case (-p'/p) = (p/p'). Reference as Part I prints it (Serre, Ch. I, 3, Theorems 5 and 6); (e) is derived in the entry from (a), (b), (d). (e) is stated for Jacobi symbols because the archive declaration used by the formal proof of R10 at that step, `Formalism.HC.jacobi_neg_recip`, is that statement (PROOF-READ); Part I itself uses Legendre symbols only. Lean line: `Formalism.HC.jacobi_neg_recip` first, then the library theorems (`jacobiSym.*`, `ZMod.χ₄_*`, `ZMod.χ₈_nat_mod_eight`) and the archive declarations `jac_two_d`, `jacobi_congr`.
7. Opening paragraph of the section: A.1.1 is now said to be used "in Part I, Sections 1 and 2" (was "Section 1"; true once item 1 of section 2 below is applied), and one sentence names A.1.6 and A.1.7 and the Sections of Part I that use them.

## 2. Places in Part I that should now cite an appendix entry

Each item: file, line (present version), what it is, the exact present text (unique in its file), the exact text after the change. Items marked "optional" are not uses of a named theorem inside a proof. Nothing else in the sentences changes.

1. `P1_S2.tex`, line 319 (A.1.1 (g); P1.S2.R09, case N = 1)
   - present: `tends to $\gamma$ as $s\to1$ (Titchmarsh, \emph{The Theory of the Riemann Zeta-function}, \S2.1;`
   - new: `tends to $\gamma$ as $s\to1$ (\cref{res:A.1.1}~(g); Titchmarsh, \emph{The Theory of the Riemann Zeta-function}, \S2.1;`

2. `P1_S1.tex`, line 75 (A.1.6 (h); P1.S1.R04 (a))
   - present: `By the identity theorem for holomorphic functions they coincide on $U$.`
   - new: `By the identity theorem for holomorphic functions (\cref{res:A.1.6}~(h)) they coincide on $U$.`

3. `P1_S1.tex`, line 33 (A.1.6 (h); paragraph after P1.S1.R02; not a proof; optional)
   - present: `by the identity theorem they therefore coincide with ours`
   - new: `by the identity theorem (\cref{res:A.1.6}~(h)) they therefore coincide with ours`

4. `P1_S2.tex`, line 116 (A.1.6 (b); P1.S2.R04)
   - present: `(the integrals over $(l,Y)$ converge to the integral over $(l,\infty)$ by dominated convergence)`
   - new: `(the integrals over $(l,Y)$ converge to the integral over $(l,\infty)$ by dominated convergence, \cref{res:A.1.6}~(b))`

5. `P1_S2.tex`, line 182 (A.1.6 (c); P1.S2.R06 Step 2)
   - present: `(Rudin, \emph{Real and Complex Analysis}, Theorem~1.38)`
   - new: `(\cref{res:A.1.6}~(c); Rudin, \emph{Real and Complex Analysis}, Theorem~1.38)`

6. `P1_S2.tex`, line 188 (A.1.6 (b); P1.S2.R06 Step 3)
   - present: `passage to the limit $Y\to\infty$ (by dominated convergence)`
   - new: `passage to the limit $Y\to\infty$ (by dominated convergence, \cref{res:A.1.6}~(b))`

7. `P1_S2.tex`, line 197 (A.1.6 (j); P1.S2.R06 Step 4)
   - present: `By Weierstrass's theorem (Rudin, \emph{Real and Complex Analysis}, Theorem~10.28)`
   - new: `By Weierstrass's theorem (\cref{res:A.1.6}~(j); Rudin, \emph{Real and Complex Analysis}, Theorem~10.28)`

8. `P1_S2.tex`, line 266 (A.1.6 (i); P1.S2.R08, the fact at the head of the proof)
   - present: `by Riemann's theorem on removable singularities (Rudin, \emph{Real and Complex Analysis}, Theorem~10.20).`
   - new: `by Riemann's theorem on removable singularities (\cref{res:A.1.6}~(i); Rudin, \emph{Real and Complex Analysis}, Theorem~10.20).`

9. `P1_S2.tex`, line 268 (A.1.6 (h); P1.S2.R08 (a))
   - present: `By the identity theorem (Rudin, \emph{Real and Complex Analysis}, Theorem~10.18)`
   - new: `By the identity theorem (\cref{res:A.1.6}~(h); Rudin, \emph{Real and Complex Analysis}, Theorem~10.18)`

10. `P1_S2.tex`, line 323 (A.1.6 (i); P1.S2.R09, case N = 1)
    - present: `it is entire by Riemann's theorem on removable singularities.`
    - new: `it is entire by Riemann's theorem on removable singularities (\cref{res:A.1.6}~(i)).`

11. `P1_S2.tex`, line 337 (A.1.6 (d); P1.S2.R09 (b))
    - present: `By the change of variables $y=e^{v}$ (Rudin, \emph{Real and Complex Analysis}, Theorem~7.26)`
    - new: `By the change of variables $y=e^{v}$ (\cref{res:A.1.6}~(d); Rudin, \emph{Real and Complex Analysis}, Theorem~7.26)`

12. `P1_S2.tex`, line 359 (A.1.6 (h); P1.S2.R10 (a))
    - present: `hence on $D$ by the identity theorem.`
    - new: `hence on $D$ by the identity theorem (\cref{res:A.1.6}~(h)).`

13. `P1_S2.tex`, line 371 (A.1.6 (h); remark rem:P1S2-hurwitz, which describes the formal route; optional)
    - present: `and extends it by the identity theorem to the entire function`
    - new: `and extends it by the identity theorem (\cref{res:A.1.6}~(h)) to the entire function`

14. `P1_S2.tex`, line 10 (A.1.6 (h); conventions of Section 2, definition of the order of vanishing; no theorem is named there; optional)
    - present: `then the Taylor series of $\varphi$ at $\rho$ has a first non-zero coefficient, and its index is the \emph{order of vanishing}`
    - new: `then the Taylor series of $\varphi$ at $\rho$ has a first non-zero coefficient, and its index is the \emph{order of vanishing} (\cref{res:A.1.6}~(h), applied on a disc centred at $\rho$)`

15. `P1_S3.tex`, line 54 (A.1.6 (f); P1.S3.R01 (a))
    - present: `Taylor's formula with integral remainder for the function $\vartheta\mapsto e^{\vartheta w}$ on $[0,1]$ gives`
    - new: `Taylor's formula with integral remainder for the function $\vartheta\mapsto e^{\vartheta w}$ on $[0,1]$ (\cref{res:A.1.6}~(f)) gives`

16. `P1_S3.tex`, line 97 (A.1.6 (a); P1.S3.R02 (b))
    - present: `and by monotone convergence $J_k=`
    - new: `and by monotone convergence (\cref{res:A.1.6}~(a)) $J_k=`

17. `P1_S3.tex`, line 318 (A.1.6 (g); P1.S3.R08)
    - present: `by compactness (the Heine--Borel theorem)`
    - new: `by compactness (the Heine--Borel theorem, \cref{res:A.1.6}~(g))`

18. `P1_S3.tex`, line 426 (A.1.6 (k); P1.S3.R11 (a))
    - present: `By Cauchy's integral formula for the derivatives (Ahlfors, \emph{Complex Analysis}, Chapter~4, Section~2.3),`
    - new: `By Cauchy's integral formula for the derivatives (\cref{res:A.1.6}~(k); Ahlfors, \emph{Complex Analysis}, Chapter~4, Section~2.3),`

19. `P1_S3.tex`, line 585 (A.1.6 (d); P1.S3.R14 (a))
    - present: `By the change of variables $y=e^v$ (Rudin, \emph{Real and Complex Analysis}, Theorem~7.26),`
    - new: `By the change of variables $y=e^v$ (\cref{res:A.1.6}~(d); Rudin, \emph{Real and Complex Analysis}, Theorem~7.26),`

20. `P1_S4.tex`, line 349 (A.1.6 (e); P1.S4.R09 Step 5)
    - present: `and the mean value theorem (applied to $P_M$`
    - new: `and the mean value theorem (\cref{res:A.1.6}~(e), applied to $P_M$`

21. `P1_S5.tex`, line 587 (A.1.7; P1.S5.R10, opening of the proof)
    - present: `We use the quadratic reciprocity law and its two supplements for Legendre symbols (Serre, \emph{A Course in Arithmetic}, Chapter~I, \S3, Theorems~5 and~6).`
    - new: `We use the quadratic reciprocity law and its two supplements for Legendre symbols (\cref{res:A.1.7}; Serre, \emph{A Course in Arithmetic}, Chapter~I, \S3, Theorems~5 and~6).`

22. `P1_S5.tex`, line 596 (A.1.7 (c); P1.S5.R10, step (c))
    - present: `If $p=2$, this is the second supplement, because $d\equiv7\pmod 8$.`
    - new: `If $p=2$, this is the second supplement (\cref{res:A.1.7}~(c)), because $d\equiv7\pmod 8$.`

23. `P1_S5.tex`, line 596 (A.1.7 (b), (d), (e); P1.S5.R10, step (c))
    - present: `By the first supplement and the reciprocity law, and because $\tfrac{d-1}2$ is odd,`
    - new: `By the first supplement and the reciprocity law (\cref{res:A.1.7}~(b) and~(d); the resulting identity is \cref{res:A.1.7}~(e)), and because $\tfrac{d-1}2$ is odd,`

24. `P1_S5.tex`, line 610 (A.1.7 (b); P1.S5.R10, (H5))
    - present: `By \textup{(D2)} and the first supplement, $\mathrm{art}(z)_d`
    - new: `By \textup{(D2)} and the first supplement (\cref{res:A.1.7}~(b)), $\mathrm{art}(z)_d`

25. `P1_S5.tex`, line 689 (A.1.7 (a); remark rem:P1.S5.chid)
    - present: `It is non-principal, because the odd prime $d$ has quadratic non-residues,`
    - new: `It is non-principal, because the odd prime $d$ has quadratic non-residues (\cref{res:A.1.7}~(a)),`

26. `P1_S5.tex`, line 689 (A.1.7 (e); remark rem:P1.S5.chid)
    - present: `for odd $p$ this is the displayed identity in step~(c) of the proof of \cref{res:P1.S5.R10}, which holds for every odd prime $p\ne d$ because $d\equiv3\pmod4$;`
    - new: `for odd $p$ this is the displayed identity in step~(c) of the proof of \cref{res:P1.S5.R10}, which holds for every odd prime $p\ne d$ because $d\equiv3\pmod4$ (\cref{res:A.1.7}~(e));`

27. `P1_S5.tex`, line 689 (A.1.7 (c); remark rem:P1.S5.chid)
    - present: `and for $p=2$ both symbols are equal to $1$, because $d\equiv7\pmod8$ and $-d\equiv1\pmod8$.`
    - new: `and for $p=2$ both symbols are equal to $1$, because $d\equiv7\pmod8$ (\cref{res:A.1.7}~(c)) and $-d\equiv1\pmod8$.`

28. `P1_S5.tex`, line 519 (A.1.7, definition of the Legendre symbol; P1.S5.R09, condition (R1); optional)
    - present: `and $\bigl(\tfrac{-d}q\bigr)=1$ (Legendre symbol).`
    - new: `and $\bigl(\tfrac{-d}q\bigr)=1$ (Legendre symbol, \cref{res:A.1.7}).`

Already citing the appendix, no change needed: `P1_S1.tex` l. 12, 17, 61, 88, 122, 124 (A.1.1); `P1_S2.tex` l. 8, 31, 193, 317, 361, 380 (A.1.2), l. 351 (A.1.3); `P1_S3.tex` l. 555 (A.1.5); `P1_S4.tex` l. 286 (A.1.4).

## 3. Lines for `blueprint/results_part15.jsonl` (proposed; not applied)

To be inserted after the line of A.1.5 (same fields, in the same order, as the existing lines; checked with `json.loads`; also in `build/scratch_appendix_P1/proposed_A16_A17.jsonl`):

```json
{"id": "A.1.6", "part": 15, "section": 1, "section_title": "Appendix A.1: Analytic basics (Parts I, II)", "kind": "classical", "title": "Standard theorems of real and complex analysis", "status": "CLASSICAL", "statement_sketch": "In the form used in Part I: (a) monotone convergence, $\\int_{(y_0,T)}H\\to\\int_{(y_0,\\infty)}H$ for $H\\ge0$; (b) dominated convergence, $\\int_{(y_0,Y)}H\\to\\int_{(y_0,\\infty)}H$ for absolutely integrable $H$; (c) termwise integration of $\\sum_l\\Theta_l$ when $\\sum_l\\int\\lvert\\Theta_l\\rvert<\\infty$; (d) change of variables $y=e^v$ on an interval; (e) mean value theorem in the form of a Lipschitz bound; (f) $e^w-1-w=w^2\\int_0^1(1-\\vartheta)e^{\\vartheta w}d\\vartheta$ and $\\lvert e^w-1-w\\rvert\\le\\frac12\\lvert w\\rvert^2e^{\\lvert w\\rvert}$; (g) Heine--Borel for closed discs; (h) isolated zeros, local factorisation and identity theorem on a connected open set; (i) Riemann's removable singularities (holomorphic off a point, continuous there); (j) Weierstrass's theorem on locally uniform limits and termwise differentiation; (k) Cauchy's integral formula for the derivatives on a circle.", "deps": [], "lean_roots": [], "census": [], "est_pages": 1.5, "note": "[Origin C | Mode cite | Evidence INF | Ready B | RefCheck pending] Reference: Rudin, Real and Complex Analysis, Thms 1.26, 1.34, 1.38, 7.26, 10.18, 10.20, 10.28; Rudin, Principles of Mathematical Analysis, Thms 5.10, 2.41; Ahlfors, Complex Analysis, Ch. 4, Sec. 2.3; (f) by a two-line computation. Mode: cite. Added on 2026-11-26 for Part I (editorial plan of batch 1, section 7; ledger L3 of P1_S2, L2 of P1_S3). Used by: P1.S1.R04 (h), P1.S2.R04 (b), P1.S2.R06 (b, c, j), P1.S2.R08 (h, i), P1.S2.R09 (i, d), P1.S2.R10 (h), P1.S3.R01 (f), P1.S3.R02 (a), P1.S3.R08 (g), P1.S3.R11 (k), P1.S3.R14 (d), P1.S4.R09 (e). No archive declaration; the library theorems used at those places are named in the Lean line of the entry (call sites PROOF-READ, Mathlib statements INFERRED); at the uses of (a), (b), (f), (j) the formalization takes another route. The theorem numbers 1.26, 1.34, 5.10, 2.41 are not printed in Part I. All references are from memory and must be checked, with theorem numbers, against the sources; the decisive check is the form of the statement. est_pages measured on the build of P15_S1 (2026-11-26)."}
{"id": "A.1.7", "part": 15, "section": 1, "section_title": "Appendix A.1: Analytic basics (Parts I, II)", "kind": "classical", "title": "The law of quadratic reciprocity", "status": "CLASSICAL", "statement_sketch": "Legendre symbol $(\\frac zp)$ for an odd prime $p$ and Jacobi symbol $(\\frac zM)=\\prod_{p\\mid M}(\\frac zp)^{v_p(M)}$ for odd $M\\ge1$. (a) $z\\mapsto(\\frac zp)$ is a non-principal real Dirichlet character modulo $p$; (b) $(\\frac{-1}p)=(-1)^{(p-1)/2}$; (c) $(\\frac2p)=(-1)^{(p^2-1)/8}$; (d) $(\\frac p{p'})=(-1)^{\\frac{p-1}2\\frac{p'-1}2}(\\frac{p'}p)$ for distinct odd primes; (e) the form used: $(\\frac{-M'}M)=(\\frac M{M'})$ for odd $M,M'\\ge1$ with $M'\\equiv3\\pmod 4$ (Jacobi symbols), in particular $(\\frac{-p'}p)=(\\frac p{p'})$ for odd primes with $p'\\equiv3\\pmod4$.", "deps": [], "lean_roots": ["Formalism.HC.jacobi_neg_recip"], "census": [], "est_pages": 0.8, "note": "[Origin C | Mode cite | Evidence PR | Ready B | RefCheck pending] Reference: Serre, A Course in Arithmetic, Ch. I, §3, Theorems 5 and 6 (for (b), (c), (d)); (e) derived in the entry from (a), (b), (d). Mode: cite. Added on 2026-11-26 for Part I (editorial plan of batch 1, section 7; ledger L1 of P1_S5). Used by: P1.S5.R10 (steps (c) and (H5)) and the remark rem:P1.S5.chid (not used in proofs). Lean: Formalism.HC.jacobi_neg_recip states (e) for Jacobi symbols (PROOF-READ; the archive's proof by the library's Jacobi reciprocity, cases M = 1 and 3 mod 4); further declarations at the places concerned: Formalism.LFunctionChainParameters.LHost.jac_two_d (second supplement at d = 7 mod 8), Formalism.HC.jacobi_congr (periodicity); library theorems jacobiSym.neg, jacobiSym.quadratic_reciprocity_one_mod_four', jacobiSym.quadratic_reciprocity_three_mod_four, jacobiSym.at_neg_one, jacobiSym.at_two, jacobiSym.mod_left, jacobiSym.mod_left' (statements INFERRED). The archive declaration is also used by UpperTheory.HF.frobG_spec (unit not identified). All references are from memory and must be checked, with theorem numbers, against the sources; the decisive check is the form of the statement. est_pages measured on the build of P15_S1 (2026-11-26)."}
```

Consequential blueprint edits (not made): the APPENDIX A LIST of `blueprint.md` (table near line 2418, and the count "113 entries; modes: cite 63, ...") would gain the rows A.1.6 and A.1.7 (both mode cite: 115 entries, cite 65); section 6 of `editorial_batch1.md` also asks that the `statement_sketch` of A.1.1 be extended: it should now list the printed parts (a) to (g) (uniqueness and primitivity of chi^*; continuation; Gamma; zeta(0) and the asymmetric equation; the symmetric equation with rn(chi); change of level; the Laurent constant gamma).

## 4. Findings

1. **Printed numbers versus ids.** A.1.6 and A.1.7 were placed after Remark `rem:A15-compare` so that the published numbers of A.1.1 to A.1.5 and of the remark do not move. As theorems and remarks share one counter, A.1.6 and A.1.7 print as the 7th and 8th items of the section (6.7 and 6.8 in the joint test build; 1.7 and 1.8 in the stand-alone build), while A.1.1 to A.1.5 print as the 1st to 5th. If the printed numbers should end in the digits of the ids, the remark must move after A.1.7 (it would then change its published number). Editor's decision.
2. **Kronecker symbol at 2 (remark rem:P1.S5.chid, present text).** The remark now uses "the Kronecker symbol (-d/p)" at p = 2 ("both symbols are equal to 1 ... -d = 1 mod 8"). The Kronecker symbol at 2 is defined neither in Part I nor in A.1.7; Part 0 names it without a definition (`P0_S2_b.tex` l. 287, condition (V2): "Here (-d/.) is the Kronecker symbol; at p = 2 its value is 1, because -d = 1 mod 8"; P0.S2.R04b (S7) in `P0_S2_a.tex` l. 250 says "the character (-d/.) of K_d"). A.1.7 covers the odd primes ((e)) and (2/d) = 1 ((c)); the value of the Kronecker symbol at 2 is a definition. Suggestion: define it in the remark (its value at 2 is 1 if -d = +-1 mod 8 and -1 if -d = +-3 mod 8). The remark is used in no proof.
3. **Title of Titchmarsh.** `P1_S2.tex` l. 319 writes *The Theory of the Riemann Zeta-function*; `P1_S1.tex` l. 92 and `P15_S1.tex` write *Zeta-Function*. Not changed (Part I is not mine; in the appendix I kept the appendix's own spelling).
4. **References not printed in Part I** were added in A.1.6 from memory, so that every part has a reference: Rudin, *Real and Complex Analysis*, Theorems 1.26 (monotone convergence) and 1.34 (dominated convergence); Rudin, *Principles of Mathematical Analysis*, Theorems 5.10 (mean value theorem) and 2.41 (Heine-Borel). NOT CHECKED (no library). All other references are those Part I prints, also from memory (RefCheck pending, editorial plan section 8, question 1). The edition of Rudin (3rd assumed) is not stated anywhere.
5. **Mathlib names** in the Lean lines of A.1.1 (g), A.1.6 and A.1.7 are spelled as at the call sites in the archive; several call sites open `Complex` and `MeasureTheory`, so the full Mathlib names may carry one of these prefixes; dot-notation calls were expanded by the type of the receiver. NOT CHECKED (Mathlib source not in the archive). List in `P15_S1.evidence.md`, section EXTENSION FOR PART I.
6. **Index evidence.** `rhx.py users` reports 0 users for `Formalism.LFunctionChainParameters.LHost.jac_two_d`, but `jac_of_dvd` (hostFactsS.lean l. 23) calls it: one more instance of W8 (textual index).
7. **Standard facts used in Part I without a name, not given an entry** (for the editor's decision): the power series expansion of a holomorphic function (`P1_S3.tex` l. 13, "so that Phi(s-w) = sum a_k w^k"; `P1_S2.tex` l. 10, covered by (h) if item 14 is applied); "two meromorphic functions equal as meromorphic functions coincide off a discrete set" (`P1_S1.tex` l. 136); the product of two absolutely convergent series and the grouping of an absolutely convergent double series (`P1_S2.tex` l. 201-205); the fundamental theorem of calculus (e.g. `P1_S2.tex` l. 188, `P1_S3.tex` l. 97); the exponential series. Algebraic facts used in Part I (Chinese remainder theorem, Lagrange's theorem, characters of finite abelian groups) are outside this appendix section; the last is proved in the text.
8. Nothing wrong was found in the audited parts A.1.1 (a) to (f), A.1.2, A.1.3, A.1.4 when they were compared with their uses in Part I; A.1.5 was not re-examined (no use in Part I outside a remark).
