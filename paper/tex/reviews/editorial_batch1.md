INCOMPLETE: paused on 2026-11-23

# Editorial plan for batch 1 (decision record, unfinished)

Author: editor-in-chief run (Fable), planning only. No section file, evidence file, blueprint file or macro file was edited.
Machine-readable copy: `paper/workflows/args/finish_batch1.json`.

## 0. Status and scope

The scope changed four times during the run; each change came from the coordinator as a user decision.

| order | scope of batch 1 |
|---|---|
| start | Part 0, Parts I, II, III, Appendix A.1 to A.3 |
| 1 | Part 0, Parts I, II, Appendix A entries they cite; Part III out |
| 2 | Part 0, Part I, Appendix A entries Part I cites; Part II out |
| 3 | Part I (P1_S1 to P1_S5) and Appendix A.1 (A.1.1 to A.1.5) only; Part 0 deferred, so references to Part 0 are outside inputs |
| 4 | STOP: Part I on hold, Part 0 first. Save what is decided. |

What this file contains: the decisions reached for Part I (sections 1 to 8), then everything gathered on Parts II and III under "NOT IN BATCH 1" (section 9, unpolished), then "NOT YET EXAMINED" (section 10), which says exactly what was not read.

Marks used below. VERIFIED = I checked it myself in the tex or in the Lean during this run. EVIDENCE = taken from an evidence, review or audit file, not re-checked. DRAFT = decided in principle, but the exact text to change was not read, so the task is not yet executable without judgment.

What I read for Part I: the ledger and review-disposition sections of the five evidence files (`P1_S1` lines 42 to 62, `P1_S2` 38 to 67, `P1_S3` 9 to 19 and 115 to 145, `P1_S4` 12 to 17 and 72 to 98, `P1_S5` 41 to 74); the lines of `P1_S1` to `P1_S4` evidence that contain STATEMENT-READ, INFERRED or "not read" (cut at 700 characters per line); the definition P1.S5.R09 (first 23 lines, and the passage on (D1), (D2)); every `\cref` from a Part I file to a label outside Part I with its context. I did not read the Part I referee reviews (they concern the drafts X and Y, not the final text).

---

## 1. GLOBAL NOTATION (Part I)

Part I is final and Fable-refereed. Every decision below keeps the printed notation; the only text changes are listed in section 2.

| # | question (source) | decision | files of the batch that change | status |
|---|---|---|---|---|
| N1 | Letter for characters of the host group G = E_0 x H in P1.S4, P1.S5 (P1_S4 E1, finding 11) | `\varphi`; trivial character `\mathbf 1`; colour character `\varphi_C`; `\varphi_Q`; detectors `G_\varphi`. Characters of the sign group G^x of a raw host are `\vartheta` (P1.S5.R09 (b)). Confirmed. | none (P1_S4 and P1_S5 already agree) | EVIDENCE (P1_S5 item 5), plus VERIFIED that P1.S5.R09 (b) writes `\vartheta` for characters of G^x |
| N2 | Iverson bracket `[P]`, operator name `\mathrm{De}` (P1_S4 E2) | confirmed as printed; no macro | none | decided |
| N3 | Constant names `K_{\zeta,0}=\log4+7`, `K_\zeta=K_{\zeta,0}+2|G_\zeta(1/2)|=8+\gamma+3\log2`, `C_d=12+\gamma+5\log2` (P1_S4 E3) | confirmed. I re-did the arithmetic of K_zeta: G_zeta(1/2) = (1/2) log 2 + (1+gamma)/2, so 2|G_zeta(1/2)| = log 2 + 1 + gamma and K_zeta = 8 + gamma + 3 log 2. | none | VERIFIED (arithmetic only; `C_d` not re-derived) |
| N4 | `\ell\colon\widehat G\to\C` against the prime `\ell` of C.2 (P1_S4 E4) | keep. Rule to record where the notation of the paper is listed: `\ell(\cdot)` with an argument is the function of P1.S4 and P1.S5; `\ell` without an argument is a prime (Galois side, from Part X on). Same device as `\vM` (von Mangoldt, "always with an argument") against `\Lev`. | none | decided; the number of occurrences in P1_S4, P1_S5 was not counted |
| N5 | Reserved letters `n` (bound summation variable of von Mangoldt sums) and `i` (exponent of a prime power) in P1.S4 (P1_S4 E6); P1.S1 and P1.S2 use `l` | dispensation: a bound variable of a sum carries no meaning outside the sum. `n` and `l` are both allowed as bound summation variables. Condition: not in a unit (statement plus proof) where `n=\abs A` also occurs free. | none decided; the condition is NOT checked in P1_S4, P1_S5 (see section 10) | DRAFT |
| N6 | P1.S3: `k`, `r`, `r'`, `a` in `a_k`, `l`; `\omega`, `R` (macros `\Weil`, `\Rrow` of later Parts); `\tau` (operator cost in C.2); `\epsilon` against `\varepsilon` (P1_S3 L3) | dispensation granted: P1.S3 is a section of pure analysis in which no rank, host, lattice or ledger occurs; its notation paragraph already declares these letters local. No change. | none | EVIDENCE that the declaration is printed (P1_S3 notation item 4) |
| N7 | P1.S1 local notation: HP, HP_prim, RH, GRH, GRH_prim; "zero-free to the right of theta"; `N^*`, `\chi^*`, `\kappa_\chi`; `l`, `l'`; `L^{\mathcal P}`, `\mathcal P`; `\Gamma_\R`, `\Gamma_\chi`, `\widehat L`; `\mathrm{rn}(\varphi)` (P1_S1 L3) | confirmed. One exact change: the imaginary unit in the proof of P1.S1.R05 becomes `\mathrm i`, as in P1.S3 (task P1_S1-3). | P1_S1 | decided; the occurrence was not located in the tex |
| N8 | P1.S2 local notation: `\operatorname{ord}_\rho`, `S_\rho`, `U_\chi`, `U_F`, `c_0`, `\Psi`, `\Xi`, `\Theta_l` (P1_S2 L4) | confirmed as local notation of P1.S2. No macro for the order of vanishing. `S_\rho` against the ramp sum `S_\chi`: not decided, see section 10. | none | partly decided |
| N9 | Chebyshev's function in Part I | Part I prints no symbol for it (P1.S4.R08 states the sums). Keep. Appendix entry A.1.4 must therefore state its bounds as sums or as `\psi(y,1)`, never as a bare `\psi(y)`, since `\psi` is the primitive character. | none | VERIFIED: `\psi(` does not occur in P1_S4.tex |
| N10 | Notation of a raw host | Part I's notation is the reference for the whole paper: sign group `G^\times=\{\pm1\}\times\{\pm1\}\times A` with elements `\omega=(\omega_q,\omega_d,\omega_A)`; axioms (R1) to (R5), (R5)(a) to (e); class `z`; `\varsigma^2=-d`; `N_{\mathcal H}=Q_Sqd`; raw host `\mathcal H`; derived facts (D1), (D2). | none in the batch | VERIFIED in P1_S5.tex (definition P1.S5.R09). Consequences for Part II: section 9. |

### Macros

No macro is needed by the Part I decisions. Proposals gathered during the run (none applied; all for the main session):

1. Later batches (Parts II, III), additions that do not clash with any macro of `macros.tex` (VERIFIED by reading `macros.tex`: `\Xfl` exists, `\wfl` and `\Xff` do not):
   - `\newcommand{\wfl}{w_{\flat}}`
   - `\newcommand{\Xff}{X_{\flat\flat}}`
2. Typography, Part I (P1_S4 E5: 13 overfull `\Lean` lines, single identifiers longer than the line). Proposed REPLACEMENT of the definition of `\Lean` (not an addition). UNTESTED: build one section with it before adopting.
   ```
   \makeatletter
   \def\Lean@brk#1.#2\@nil{#1\ifx\relax#2\relax\else.\allowbreak\Lean@brk#2\@nil\fi}
   \renewcommand{\Lean}[1]{\par\noindent\textsc{Lean.}\ {\small\ttfamily\raggedright\Lean@brk#1.\relax\@nil\par}}
   \makeatother
   ```
   It inserts `\allowbreak` after every dot of the argument. It is compatible with the files that already write `\allowbreak{}` after dots.
3. Later batch (Part II, P2_S5): `\Sha` prints no glyph (24 missing-character warnings; EVIDENCE P2_S5 item 2). Proposed replacement, UNTESTED, needs the font `wncyr10`:
   ```
   \DeclareFontFamily{U}{wncy}{}
   \DeclareFontShape{U}{wncy}{m}{n}{<->wncyr10}{}
   \DeclareSymbolFont{mcy}{U}{wncy}{m}{n}
   \DeclareMathSymbol{\Sha}{\mathord}{mcy}{"58}
   ```

---

## 2. PER FILE (Part I)

Each editors' note of the five evidence files is listed with what happens to it. "Task" refers to the task ids of the JSON file.

### P1_S1

| note | disposition |
|---|---|
| L1 (extend A.1.1) | Requirement on Appendix A (section 7): A.1.1 must contain the items (i) to (v) listed there. No change in P1_S1 (it already cites `res:A.1.1`). |
| L2 (deps) | blueprint only (section 6). |
| L3 (local notation) | confirmed (N7). Task P1_S1-3. |
| L4 (references from memory) | The references stay as printed. Their verification belongs to the entry A.1.1 (section 7) and needs a source: section 8. |
| L5 (Appendix B.2 lists R04, origin R) | later batch: Appendix B is not in batch 1. Recorded in section 9. |
| L6 (Mathlib statements inferred) | section 5, item K1. |
| R02.3 (c), numbering of the five statements | Task P1_S1-2 (the reference to `res:P14.S8.R03a` becomes a reference to the opening). |

Tasks.

- **P1_S1-1 (input, DRAFT).** Insert the unnumbered opening "Statements referred to" of section 4 below at the top of `P1_S1.tex`, before `\section{The theorems and the classical reductions}` or directly after it (the main session decides the heading level when it assembles the PDF). New labels: `res:P1.S0.I1` to `res:P1.S0.I4`.
- **P1_S1-2 (crossref).** Exact replacements (old text VERIFIED in the tex, line numbers of the current file):
  - line 5: `This section reduces the theorems stated in the Introduction to a single statement about primitive characters.` becomes `This section reduces the statements of the Main Theorem (\cref{res:P1.S0.I1}) to a single statement about primitive characters.`
  - line 5: `which is the Main Theorem (\cref{res:P0.S1.R01})` becomes `which is statement~(iii) of the Main Theorem (\cref{res:P1.S0.I1})`
  - line 5: `The results are used in the corollary of the Introduction (\cref{res:P0.S1.R02}) and in the final section of Part XIV (\cref{res:P14.S8.R02,res:P14.S8.R03a});` becomes `The results are used, in Part~XIV of the paper, to pass from $\mathrm{HP}_{\mathrm{prim}}$ to the five statements of the Main Theorem (\cref{res:P1.S0.I1});`
  - line 31: `(\cref{res:P14.S8.R03a})` becomes `(\cref{res:P1.S0.I1})`
  - line 33: `The statements above exclude that point, as required by the general conventions (\cref{res:P0.S2.R01}).` becomes `The statements above exclude that point: in this paper a statement ``$L(s,\chi)\ne0$'' never includes the point $s=1$ for a principal character $\chi$.`
- **P1_S1-3 (notation, DRAFT).** In the proof of P1.S1.R05 write the imaginary unit as `\mathrm i` (one occurrence according to the evidence file; not located by me).

### P1_S2

| note | disposition |
|---|---|
| L1 (Laurent behaviour of zeta at 1 has no entry) | Add it to A.1.1 as item (v) (section 7). Task P1_S2-1 (DRAFT): in P1.S2.R09, case N = 1, cite `\cref{res:A.1.1}` and keep the two book references. |
| L2 (form of A.1.2) | Requirement on Appendix A: A.1.2 is stated for every Dirichlet character of any modulus, Re s >= 1, (chi != 1 or s != 1), which includes L(1,chi) != 0. If the published form is for primitive characters, the three-line reduction of L2 is printed inside A.1.2. No change in P1_S2. |
| L3 (Rudin 1.38, 7.26, 10.18, 10.20, 10.28 from memory) | New Appendix entry A.1.6 "Standard theorems of real and complex analysis" (section 7). Task P1_S2-2 (DRAFT): add `\cref{res:A.1.6}` at each of these citations. |
| L4 (notation) | confirmed (N8), except `S_\rho` (section 10). |
| L5 (blueprint) | blueprint only (section 6). |
| L6 (Section 3 should write C and v, not C_0 and u) | The final P1_S3 uses `v` (EVIDENCE: P1_S3 notation item 1). Whether the final P1_S3 still writes the growth constant as `C_0` (the macro `\Czero` is the design constant 3) was NOT checked: section 10. |
| L7 (exceptional element of a general level kept) | dismissed: Part I treats general levels as the Lean does (`Level.psK`); C.5 item 6 only permits dropping it. No change. |

### P1_S3

| note | disposition |
|---|---|
| L1 (comparison with Turan, Knapowski-Turan, Pintz not made) | The text makes no novelty claim ("we know no reference for the form above"), which is the wording W11 asks for. No change. The comparison itself needs a library: section 8. |
| L2 (Rudin 7.26, Ahlfors, Heine-Borel) | entry A.1.6. Task P1_S3-2 (DRAFT). |
| L3 (letters) | dispensation (N6). No change. |
| L4 (Introduction must state lambda-windows as in R16; Theorem A is R16 (c)) | Part 0 is deferred. Recorded as a requirement on Part 0 in section 9. In Part I the references to the Introduction are removed: task P1_S3-1. |
| L5 (blueprint) | blueprint only (section 6). |
| L6 (printed numbers do not match the ids R01 to R17) | dismissed: every reference goes through labels; P1.S2 has the same feature. No change. |

Tasks.

- **P1_S3-1 (crossref).** Exact replacements (old text VERIFIED in the tex):
  - line 5: `This section proves Theorem A of the Introduction (\cref{res:P0.S1.R04}).` becomes `This section proves Theorem~A (\cref{res:P1.S3.R16}~(c)).`
  - line 5: `(\cref{res:P14.S8.R01}; outline in \cref{res:P0.S1.R10})` becomes `(Part~XIV of the paper; see \cref{res:P1.S0.I3})`
  - line 634: delete `; this is the notion of the Introduction (\cref{res:P0.S1.R03})` (the definition is complete without it).
  - line 638: `This is Theorem A of the Introduction (\cref{res:P0.S1.R04}).` becomes `This is Theorem~A.`
  - line 692: `(\cref{res:P14.S8.R01})` becomes `(\cref{res:P1.S0.I3})`
- **P1_S3-2 (crossref, DRAFT).** Add `\cref{res:A.1.6}` at the citations of Rudin 7.26, of Cauchy's formula for derivatives (Ahlfors) and of Heine-Borel.

### P1_S4

| note | disposition |
|---|---|
| E1 | confirmed (N1). |
| E2 | confirmed (N2). |
| E3 | confirmed (N3). |
| E4 | keep, with the rule of N4. |
| E5 (`\Lean` breakable at dots) | macro proposal 2 of section 1 (untested). No change in the file. |
| E6 | dispensation (N5); the co-occurrence check is open (section 10). |
| E7 (the gap is defined for a_t > 0 and weights positive on Phi; P1.S5 must use it only there) | Half settled by the evidence of P1_S5 (finding Y1: the text states a_t >= (x-1)b > 0). The positivity of the weights w_{u,j} on Phi in P1.S5 was NOT checked: section 10. |

No task decided for P1_S4. Its only reference outside Part I is `res:A.1.4` (VERIFIED).

### P1_S5

| note | disposition |
|---|---|
| Item 4 (roots of R06, R08) | blueprint only (section 6). |
| X1 (the statement of R08 is printed between R07 and R04, its proof after the proof of R06) | PROPOSED, not final: move the statement of R08 (with its `\Lean` line) to directly before its proof, after the proof of R06, and delete the two bridging sentences. Reason: after the correction of the roots, R04, R05, R06 do not use R08, and the proof of R08 uses R04 and R06 (EVIDENCE). I did not read the passage, so this is not yet a task: section 10. |
| L1 (quadratic reciprocity cited from Serre) | New Appendix entry A.1.7 (section 7). Task P1_S5-2 (DRAFT): cite `\cref{res:A.1.7}` in R10 and keep the Serre reference. |
| L2 ((I1) to (I4) on induced characters proved in the text) | KEEP the printed proofs. They rest on P1.S1.R02 (2) alone and were refereed; replacing them by a citation from memory would lower the level of verification. No Appendix entry. |
| L3 (citation of "Step 2 of the proof of P1.S4.R05" for the number of characters of E_0 x H') | Not decided: I did not read Step 2 to confirm that it is written for an arbitrary finite abelian group. Section 10. |
| L4 (Lean bodies not read) | section 5, item K5. |
| L5 (remark `rem:P1.S5.chid` states the identification of the Legendre symbol modulo d with chi_{-d} without proof) | DRAFT: add "by the law of quadratic reciprocity (\cref{res:A.1.7}), since $d\equiv3\pmod4$" to the remark. The remark was not read. |
| L6 (`Formalism.MainNotions.Lnk.char_at` on the Lean line of R12) | Not decided: the statement of `Lnk.char_at` was not read. Section 10. |
| L7 (hypothesis k > 0 in R07) | dismissed: explicit convention in place of the Lean value of a division by zero (C.1 item 6). No change. |

Tasks.

- **P1_S5-1 (crossref).** Exact replacements (old text VERIFIED in the tex):
  - line 7: `Theorem~B is combined with Theorems A, C, D and V in the proof of the Main Theorem (\cref{res:P14.S8.R01}); its form in the packaging of the formalization is \cref{res:P14.S7.R04}.` becomes `Theorem~B is combined with Theorem~A and with three theorems of later Parts in the proof of the Main Theorem (\cref{res:P1.S0.I3}); its form in the packaging of the formalization is described in \cref{res:P1.S0.I4}.`
  - line 566: `For the hosts constructed in Part~II, \textup{(D1)} and \textup{(D2)} are proved there (\cref{res:P2.S1.R03}); in this section they are hypotheses.` becomes `\textup{(D1)} and \textup{(D2)} are proved in Part~II of the paper (\cref{res:P1.S0.I2}); in this section they are hypotheses.`
  - line 806: `it is derived there from the skeleton inequality of Part~III, and the resulting statement is \cref{res:P14.S7.R04}.` becomes `it is derived there from the skeleton inequality of Part~III of the paper (\cref{res:P1.S0.I4}).`
- **P1_S5-2 (crossref, DRAFT)** and the proposed move of R08: see the table.

---

## 3. LEDGER CLOSURE

Part I has no Ledger remark (`ledger_index.md`: Part 1, 0 remarks). Parts II and III are not in batch 1; closure not planned. What was gathered on the five Ledger remarks of Part III is in section 9.

---

## 4. INPUTS FROM OUTSIDE THE BATCH (Part I)

All references from Part I to labels outside Part I and Appendix A (VERIFIED by a script over the five files; list complete for `\cref`, `\Cref`, `\ref`, `\eqref`):

| reference | where | role | instruction |
|---|---|---|---|
| P0.S1.R01 | P1_S1 l. 5 (section opening) | pointer | repoint to `res:P1.S0.I1` (task P1_S1-2) |
| P0.S1.R02 | P1_S1 l. 5 | pointer | reworded (task P1_S1-2) |
| P0.S2.R01 | P1_S1 l. 33 (text after the definition R02) | pointer to a convention | the convention is stated in place (task P1_S1-2) |
| P14.S8.R02, P14.S8.R03a | P1_S1 l. 5, l. 31 | pointer | repoint to `res:P1.S0.I1` (task P1_S1-2) |
| P0.S1.R04, P0.S1.R10, P14.S8.R01 | P1_S3 l. 5 (section opening) | pointer | task P1_S3-1 |
| P0.S1.R03, P0.S1.R04 | P1_S3 l. 634, 638 (inside the statement of R16) | pointer ("this is the notion / the theorem of the Introduction") | deleted or reworded (task P1_S3-1) |
| P14.S8.R01 | P1_S3 l. 692 (remark after R17) | pointer | task P1_S3-1 |
| P14.S8.R01, P14.S7.R04 | P1_S5 l. 7 (section opening) | pointer | task P1_S5-1 |
| P2.S1.R03 | P1_S5 l. 566 (end of the definition R09) | pointer: (D1), (D2) are hypotheses in Part I | task P1_S5-1; named input I2 |
| P14.S7.R04 | P1_S5 l. 806 (sentence between the statement and the proof of R15) | pointer | task P1_S5-1 |

No proof of Part I uses a result outside Part I and Appendix A.1 (VERIFIED for references made by label: none of the references above is inside a `proof` environment. Not verified for uses without a label).

Mentions without a label: "Part XIV" (P1_S1 l. 5), "Part II" (P1_S5 l. 566, l. 717), "Part III" (P1_S5 l. 806), "Theorems A, C, D and V" (P1_S5 l. 7). After the tasks above only l. 717 remains ("this is the form in which the conditions are stated in the formalization and in Part~II"); it is a plain pointer and may stay, with "of the paper" added.

### The opening "Statements referred to" (DRAFT of the LaTeX)

Decided: the opening has one list. I1 is printed precisely. I2 is printed precisely but its match with the Lean is only partly checked. I3 and I4 cannot be printed precisely in a document that contains Part I alone, because their statements need the notions "host over ranks", "family" and "tied record" of Parts II, III and XIV; they are given as descriptions marked as such, with their Lean roots. The lead paragraph says plainly that this document does not prove the Main Theorem.

Lean read for it (VERIFIED, statements): `DirichletLNonvanishingRightOfHalf`, `RiemannZetaZerosOnLine`, `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine` (Statements.lean, bodies read), `riemannHypothesis : RiemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` (Main.lean), `UpperTheory.EveryCharacter` (same body as `DirichletLNonvanishingRightOfHalf`), `UpperTheory.Top.zeroFreeAll_of_topG` (statement and body), `UpperTheory.Comparison₂.core_gm` (statement and the first 22 lines of the body: it applies `Deduction.ch_core` with the constant max(e_D+e_L,0)+3), `Formalism.HC.HostRaw.der : HostDer H` for every raw host H, `Formalism.HC.HostDer` (fields `art_surj`, `art_ch` and the first 40 lines). Not read: Mathlib's `RiemannHypothesis`; the correspondence of `(H.art u).1.2` with the coordinate `\omega_d` (inferred from `art_ch` and `ps_d`); P14.S8.R02 as written; the statements of Theorems C, D, V.

```latex
\subsection*{Statements referred to}
This document is Part~I of a longer paper. It proves Theorem~A (\cref{res:P1.S3.R16}~(c)) and
Theorem~B (\cref{res:P1.S5.R15}), and the classical reductions of
\cref{res:P1.S1.R04,res:P1.S1.R05,res:P1.S1.R06}. It does not prove the Main Theorem.
The statements \textup{(I1)} to \textup{(I4)} below are proved in other Parts of the paper;
they are listed because the text refers to them, and no proof in this Part uses them.
The notation is that of \cref{res:P1.S1.R02} and \cref{res:P1.S5.R09}.
\begin{enumerate}[label=\textup{(I\arabic*)},leftmargin=*]
\item\label{res:P1.S0.I1} \emph{Main Theorem (proved in Part~XIV).} The following five statements hold.
\textup{(i)} $\mathrm{RH}$: if $\zeta(s)=0$, $s\notin\{-2,-4,-6,\dots\}$ and $s\ne1$, then $\re s=\tfrac12$.
\textup{(ii)} The same statement, as it is written out in the formalization.
\textup{(iii)} $\mathrm{HP}$: for every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ and
every $s\in\C$ with $\re s>\tfrac12$ and \textup{(}$\chi\ne1$ or $s\ne1$\textup{)}, $L(s,\chi)\ne0$.
\textup{(iv)} $\mathrm{GRH}$: for every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ and
every $s\in\C$ with $0<\re s<1$ and $L(s,\chi)=0$, $\re s=\tfrac12$.
\textup{(v)} $\mathrm{GRH}_{\mathrm{prim}}$: the same for primitive $\chi$.
\Lean{riemannHypothesis, riemannZeta\_eq\_zero\_re, LFunction\_ne\_zero\_of\_half\_lt\_re,
LFunction\_eq\_zero\_re, LFunction\_eq\_zero\_re\_of\_isPrimitive}
\item\label{res:P1.S0.I2} \emph{Derived facts of raw hosts (proved in Part~II).} Every raw host
\textup{(}\cref{res:P1.S5.R09}~\textup{(c))} satisfies \textup{(D1)} and \textup{(D2)}.
\Lean{Formalism.HC.HostRaw.der, Formalism.HC.HostDer}
\item\label{res:P1.S0.I3} \emph{The final assembly (Part~XIV; described, not stated).} The proof of
statement~\textup{(iii)} for primitive characters applies \cref{res:P1.S3.R17} to the detector of a
primitive character $\psi$. The upper bound for the detector is supplied by Theorem~B, and the
hypotheses of Theorem~B are supplied by three theorems of later Parts: hosts exist on windows of
ratio $\tfrac32$ (Theorem~C, Part~II), tied families exist and satisfy the gap bound (Theorem~D,
Parts~III to~XIV), and a bound on windows for sums of lengths of Tate--Shafarevich groups
(Theorem~V, Part~XII). Their statements use notions that are not defined in this Part.
\Lean{UpperTheory.Top.zeroFreeAll\_of\_topG, Formalism.HC.zeroFreeOn\_of\_tiedWin\_cyc}
\item\label{res:P1.S0.I4} \emph{The detector bound at tied scales (Part~XIV; described, not stated).}
In the formalization the gap bound \textup{(3)} of \cref{res:P1.S5.R15} is derived from a record of
inequalities attached to a host, with exponents $e_D$, $e_L$, and Theorem~B is then applied with
$c=\max(e_D+e_L,0)+3$; the result is $\Gdet(x)\le x^{1/2+(e_D+e_L+7)\eps}$ for all large $x$.
\Lean{UpperTheory.Comparison\textsubscript{2}.core\_gm, Deduction.ch\_core}
\end{enumerate}
```

Open points of this draft: (1) item (i)/(ii): compare with the definition of RH in P1.S1.R02 before printing (the Lean statement has the hypothesis s != 1; I did not compare it with the printed definition); (2) I2: confirm that (D1) is the field `art_surj` and (D2) the field `art_ch` in the paper's coordinates, and that the raw host of P1.S5.R09 (c) is `Formalism.HC.HostRaw` (EVIDENCE from P2_S1_a: its nine axioms are the 26 fields); (3) I4: confirm in the rest of the body of `core_gm` that `c = max(e_D+e_L,0)+3` gives the printed exponent; (4) the heading level and whether `\subsection*` fits the assembled PDF.

### Conventions of the blueprint that Part I relies on without defining them

Only partly examined. Established so far:

| convention | used in Part I | where to define it in Part I |
|---|---|---|
| "L(s,chi) != 0" excludes s = 1 for principal chi (C.1 item 6) | P1_S1 l. 33 refers to P0.S2.R01 for it | stated in place by task P1_S1-2 |
| lambda-windows | P1.S3.R16 | already defined there; the pointer to the Introduction is deleted (task P1_S3-1) |
| names "Theorem A", "Theorem B", "Main Theorem" | P1_S1, P1_S3, P1_S5 | the opening (I1 and its lead paragraph) |
| origin marks `[F]`, `[C]`, `[R]` after each result (C.1 item 10) and the "Lean." line (C.1 item 9) | every unit | NOT defined anywhere in Part I as far as I saw. Proposal: one sentence in the lead paragraph of the opening: "After each numbered result, [F] means that statement and proof follow the formalization, [C] that the result is cited, [R] that the proof printed is a reduction written for this exposition; the line 'Lean' names the declarations of the formalization that the result states." Not yet added to the draft above. |
| the symbols of C.2 used in P1.S4 and P1.S5 (scale x, epsilon, b, a, the bracket, ranks k, m, t, top set, thick set, Phi, the place map, the inert count and its main term, gap, K_o(psi)) | P1.S4, P1.S5 | NOT examined: whether each is defined in the conventions paragraphs of P1.S4 and P1.S5 (section 10) |

---

## 5. KEY RESULTS: what in Part I was not read against the Lean

Source: the evidence files. Lines of `P1_S1` to `P1_S4` evidence were read cut at 700 characters, so a list may continue beyond what is shown here; `P1_S5` is known only through its ledger entry L4 (short names, not expanded to full names, not checked with `sig`).

| id | unit | what is unread | note |
|---|---|---|---|
| K1 | P1.S1.R02 to R06 | statements of the Mathlib lemmas `DirichletCharacter.LFunction_changeLevel`, `IsPrimitive.completedLFunction_one_sub`, `LFunction_eq_completed_div_gammaFactor`, `riemannZeta_one_sub`, `riemannZeta_ne_zero_of_one_le_re`, `LFunction_modOne_eq`, `LFunction_eq_LSeries`, `differentiable_LFunction`; the call site of `differentiableAt_LFunction` (reported by the referee, not re-located) | Mathlib is not in the archive index; a check needs the Mathlib source. The printed proofs do not depend on these statements (EVIDENCE L6). |
| K2 | P1.S2 | R02: the private helpers behind `PChar.of_self`, `PChar.of_one`, `PChar.of_inv` (statement level). R03: `level_family_wt_pos`, `level_family_adm`, `level_family_sum`. R04: `Deduction.mellin_Gchi_of_ne_one_norm` (statement-read by the final editor; proof-read by the writer of draft Y and the referee). R05: `measurable_Gchi_floor`. R06: `mellin_Gchi_modOne_sum`, `mellin_Gchi_of_ne_one_ne`, `mellin_Gchi_of_ne_one_hasSum`, `mellin_Gchi_of_ne_one_ramp`, and the `_int`, `_term`, `_log_int` helpers. R10: `ofReal_cpow_conj`, `Gammaℝ_conj`, `hurwitz_conj_of_re`, `differentiable_reg`, `pole_conj`, `hurwitz_conj_real`, `Deduction.deriv_conj_comp_conj` | R10 (a) is printed as a reduction to A.1.3, not the formal route (origin R). |
| K3 | P1.S3 | every Mathlib statement named in a proof body (list in the evidence file, line 7, longer than what I saw); the application in P14.S8.R01 (inferred, not used in a proof); "`lemmaL` is used only through `zeroFree_of_rpow_window`" (index evidence only) | |
| K4 | P1.S4 | R02: `AN.truncC`, `AN.truncR`, `sum_cut` (statements only). R05: Mathlib `AddChar.sum_apply_eq_ite` (inferred; the text proves the statement of `PB.ortho` itself). R06: `askExp`, `lunram`, `lsplit`, `ld`, `ramifiedPrimeTerm_eq_zero_of_lt_ramifiedPrime`, `sum_vonMangoldt_primePow` (statements only in the final pass; bodies read by the writer of draft X and the referee). R07: `inner_eq`, `term_real`, `sum_cut` (statements only). R08: Mathlib `Chebyshev.psi_le`, `Chebyshev.psi_le_const_mul_self`, `Chebyshev.psi_eq_zero_of_lt_two`, `Real.pow_div_factorial_le_exp`, `Nat.factorial_le_pow`, `ArithmeticFunction.vonMangoldt_sum` (not readable); the text deduces one bound from (i) where the Lean quotes `psi_le_const_mul_self`. R09: that Mathlib's Euler constant is the limit used (inferred) | |
| K5 | P1.S5 | R07: bodies of `SZ.T1` to `SZ.T4`. R02: `CR.norm_avg_le`, `CR.card_S_le`, `CR.De_re`, `CR.card_char`. Unit not identified by me: `thick_filter`, `thick_inj`, `toE_bij`, `chr_bij`, `Gz_eq`, `gChi_eq`, `parts_of_eq`, `jac_two_d`, `jacobi_neg_recip` (statements read); `jacobi_congr`, `exists_unit_crt`, `mem_localUnits_iff`, `CR.partner_inPhi`, `CR.GC_host`, `SZ.nT_bound`, `kept_iff` (inferred) | "In every case the printed proof is a complete computation that does not depend on these bodies" (EVIDENCE L4). |

What a proof-level check should do with K2, K4, K5: read each listed body and confirm that the printed step is the same statement; where the printed proof takes its own route, confirm that the printed step proves the Lean statement.

---

## 6. BLUEPRINT CORRECTIONS (not applied)

Part I, `results_part1.jsonl` (all EVIDENCE):

- P1.S1: add P1.S1.R02 to the deps of R03, R04, R05; add A.1.1 to the deps of R05, R06.
- P1.S2: remove `GlobalTheory.HkLocal.logDeriv_local` from the roots of P1.S2.R13; add A.1.2 to the deps of R01, R06, R09, R10; add P1.S1.R02 to the deps of R02, R03.
- P1.S3: the `lean_roots` of R05, R11, R15 list declarations stated in R01, R04, R07, R10, R12, R06, R14; the sketches of R12, R15 state the second root; deps to add: R05 -> R01; R13 -> P1.S2.R12, R04; R14 -> R06 (definition `def:P1S3-window`); R16 -> P1.S2.R02, P1.S1.R02.
- P1.S5: first root of R08 = `Deduction.ch_core` (not `sum_Th`); `sum_Th` belongs to R03; first root of R06 = `one_char`; deps R04: [P1.S4.R07, P1.S4.R11, P1.S5.R02, P1.S5.R03]; R06: [P1.S4.R10]; R08: add P1.S5.R04, P1.S5.R06; place R08 after R06 in the file. `Formalism.MainNotions.Lnk.char_at` (root of R12): to be moved to the unit that uses it (not decided, section 10).
- Appendix A (`results_part15.jsonl`): extend A.1.1 and fix the form of A.1.2 (section 7); new lines A.1.6, A.1.7 if the proposal of section 7 is accepted.

Corrections gathered for `results_part2.jsonl` and `results_part3.jsonl`: section 9.

---

## 7. APPENDIX A (Part I)

Entries cited by Part I (VERIFIED by script): A.1.1 (P1_S1), A.1.2 (P1_S2), A.1.3 (P1_S2), A.1.4 (P1_S4), A.1.5 (P1_S3, in a remark).

What Part I needs each entry to contain:

- **A.1.1** (blueprint title: functional equations of zeta and of L(s,chi), chi primitive; Gamma_R has no zeros; change of level with Euler factors). Must also contain (EVIDENCE P1_S1 L1, P1_S2 L1): (i) every Dirichlet character modulo N is induced by exactly one character modulo its conductor N^* | N, and that character is primitive; (ii) analytic continuation of L(s,chi): entire if chi != 1, holomorphic on C minus {1} if chi = 1; (iii) zeta(0) = -1/2; (iv) Gamma is meromorphic on C with poles exactly at 0, -1, -2, ... and has no zeros; (v) zeta(s) - 1/(s-1) tends to gamma as s tends to 1. Normalisations to record: xi(1-s, chi-bar) = W(chi) xi(s, chi) with xi(s,chi) = (N/pi)^{(s+kappa)/2} Gamma((s+kappa)/2) L(s,chi) for primitive chi; zeta(1-s) = 2 (2 pi)^{-s} Gamma(s) cos(pi s/2) zeta(s).
- **A.1.2**: the form for every Dirichlet character of any modulus, Re s >= 1, (chi != 1 or s != 1).
- **A.1.3**: L(s-bar, chi-bar) = conjugate of L(s,chi); used in P1.S2.R10 (a).
- **A.1.4**: the two bounds proved in full as P1.S4.R08; the entry may point to P1.S4.R08. No bare `\psi(y)` (N9).
- **A.1.5**: Landau's theorem, cited in a remark only; no proof uses it.

Classical facts used in Part I that have no entry, and the decision:

| fact | where | decision |
|---|---|---|
| Rudin, Real and Complex Analysis, Theorems 1.38, 7.26, 10.18, 10.20, 10.28; Cauchy's integral formula for derivatives (Ahlfors, Ch. 4, 2.3); Heine-Borel | P1.S2 (R06, R09 and others), P1.S3 | new entry **A.1.6** "Standard theorems of real and complex analysis", stating each in the form used; the text keeps the book references and adds `\cref{res:A.1.6}` (tasks P1_S2-2, P1_S3-2, DRAFT) |
| Law of quadratic reciprocity and the two supplements (Serre, Course in Arithmetic, I §3, Theorems 5, 6) | P1.S5.R10; remark `rem:P1.S5.chid` | new entry **A.1.7** (task P1_S5-2, DRAFT) |
| Facts (I1) to (I4) on induced characters and conductors | P1.S5, before R09 | keep the printed proofs; no entry |
| Characters of finite abelian groups (number of characters, orthogonality) | P1.S4.R05 Steps 1, 2; P1.S5 conventions | proved in the text (EVIDENCE); no entry |
| Chebyshev's primorial bound, Mertens | P1.S4.R08 | proved in the text; A.1.4 records the form |
| Laurent behaviour of zeta at 1 | P1.S2.R09 | item (v) of A.1.1 |

A.1.6 and A.1.7 do not exist in `results_part15.jsonl`; the batch as fixed by the user is "A.1.1 to A.1.5". Adding them is a proposal that the main session must accept before the DRAFT tasks are released. Alternative if it is refused: the direct book citations stay as they are and are listed in the reference check of the appendix.

---

## 8. OPEN QUESTIONS FOR THE USER

1. Reference checking. Every textbook and paper citation of Part I is from memory (the evidence files say so), and the agents have no library and no network. Either a source is made available for a check of the theorem numbers, or the released PDF marks the citations as unverified. This is the user's decision.
2. Nothing else so far. (The comparison of P1.S3.R13 with Turan, Knapowski-Turan and Pintz is part of question 1.)

---

## 9. NOT IN BATCH 1 (material gathered on Parts II and III and on Part 0, unpolished)

Everything here is from the evidence files, reviews and audits, with a few checks of mine in the tex (marked VERIFIED). None of it is a finished plan.

### 9.1 Requirements on Part 0 (deferred)

- P0.S1.R03 must state lambda-windows in the form of P1.S3.R16 (with Y > 0), or cite R16. P0.S1.R04 (Theorem A) is P1.S3.R16 (c); P0.S1.R05 (Theorem B) is P1.S5.R15.
- P0.S2.R01 must state the convention on s = 1 for principal characters and the conventions on characters of P1.S1.R02.
- The notation table of Part 0 must record: `\ell(\cdot)` with an argument (N4); the dispensation for bound summation variables (N5); the local letters of P1.S3 (N6); the raw-host notation of P1.S5.R09 as the reference (N10).
- The numbering (i) to (v) of the five statements used in P1.S1 (after R02) must agree with Part 0 and P14.S8.R03a.
- Once Part 0 exists, the opening of section 4 can be replaced by references to Part 0.

### 9.2 Part II: notation questions and where I stood

- Raw host, Part II against Part I (VERIFIED in the tex). Part II writes G for G^x, coordinates (g_1, g_2, g_A) in P2_S1_a but (g_1, g_2, t) in P2_S1_b and `t(\sigma)` in P2_S4_a, axioms (RH1) to (RH9) (47 citations: P2_S1_a 30, P2_S1_b 9, P2_S4_a 5, P2_S5 2, P3_S4_a 1), the residue `u` in `\mathrm{art}(u)` (P2_S1_a 54, P2_S1_b 29), `y` for the square root of -d, `N` or `N_H`, host `H`, characters `\theta` of G. Correspondence of the axioms (EVIDENCE P2_S1_a finding 9): (RH1) = (R1) and "nu >= 2" of (R2); (RH2) = rest of (R2); (RH3), (RH4) = (R3); (RH5) = (R4) and (R5)(a); (RH6) to (RH9) = (R5)(b) to (e).
  Direction I was taking (not final): P1.S5.R09 is the one definition; the paragraph of P2_S1_a becomes a declared recall with a printed dictionary and keeps the labels (RH1) to (RH9); the coordinates of Part II change to Part I's subscripts (`\omega_q`, `\omega_d`, `\omega_A`; `\mathrm{gal}(\sigma)_q` and so on), which also removes the clash of the coordinate `g_1` with the level prime `g_1` inside P2_S4_a and of `t` with the rank `t`.
- P2_S1_b still writes `\xi=\mathrm{pr}_B\circ\eta` (VERIFIED, statement of P2.S1.R11); P2_S1_a renamed this map `\beta`. P2_S1_b must follow; it must also write the A-coordinate as P2_S1_a does.
- `\Thick`: P2.S4.R05 (P2_S4_a) uses it for a set of natural numbers; P2_S4_b, P2_S5, P3_S4_a use `S_2` for that set and `\Thick=\{z a_0+v_0\}` for the subset of A; P1_S5 uses `\Thick` 32 times (not examined in which sense). Direction: `S_2` for the integer set, `\Thick` for the subset of A; change P2_S4_a (19 occurrences) and remove the identification sentences of P2.S5.R07.
- Chebyshev functions: P2_S2_a defines `\psi(y,\chi)`, `\psi_0(y,\chi)` and says the two-argument symbol is not the character (VERIFIED); P2_S2_b, P2_S2_c, P2_S3_b use the same; P2_S3_a writes `\Psi(X)` and `\vartheta(X)` (9 occurrences). Direction: two-argument `\psi(y,\chi)` everywhere, `\psi(X,1)` in P2_S3_a; the Appendix titles already use this form.
- Constants across chunks: P2_S2_c now uses `C_loc`, `c_zf`, `c_ex`, `c_beta`, `A_beta` (EVIDENCE, review response 1, 2); P2.S5.R07 was corrected by the audit to `C_Lin`; P2_S3_b should call the constant of P2.S3.R04 `C_*`, not `C_m` (EVIDENCE, not checked). C.4 level 6 should say C_8 >= max(C_Lin, C_0') (EVIDENCE P2_S4_a: Lean `max C0 C1` in `hostOfFieldOf`).
- `(U,m_0,a_0)` (admitted triples, P2.S2.R16, P2_S3_a, P2_S3_b) against the generator `a_0` of a frame: the two never occur in one file (VERIFIED by grep). Direction: keep, declared local.
- `u` for residues in P2.S1: `v` is already used there for elements of (Z/M)^x, so a rename has no free candidate. Direction: keep, declared local.
- Auxiliary lemmas with provisional labels: `res:P2.S2.R22.L1` to `L3`, `res:P2.S3.R10.L1`, `res:P2.S3.R11.L1`, `res:P2.S4.R09.L1` to `L4`. Direction: the labels become final (the pattern `<unit>.L<k>` is used throughout the paper); the blueprint gets the lines.
- Origin marks. P2.S2.R01, R02: C to R (the Lean forms are not the published ones; the printed proof is a reduction). P2.S2.R14: R to F (the proof follows the formal proof). P2.S2.R15: follows the formal route since revision 2; F to be confirmed by reading its remark. P2.S4.R03: R to F (Behrend cited for attribution).
- Density. P2.S2.R03 and P2.S2.R05 are used by no printed proof. Direction: keep both with their closing notes.
- `WinPair`: P2.S1.R11a (5) points forward to P2.S3.R01 for "admissible pairs". Not examined whether a proof of P2.S1 uses the notion before P2.S3.R01.
- P2.S3.R11 contains the now redundant sentence "so P2.S3.R11.L1 applies" (EVIDENCE, audit repair): to be reworded.
- Textbook citations without Appendix entry: the list (ANT1) to (ANT11) of P2_S1_a; Washington Ch. 2 (P2.S1.R09); Apostol Theorems 11.5, 11.7, 11.12 (P2.S2.R17c); Borel-Caratheodory, Titchmarsh, Theory of Functions 5.5 (P2.S2.R17e); residue theorem (Ahlfors), Poisson summation (Stein-Shakarchi), ray class groups (Neukirch) in P2_S2_c; Ireland-Rosen 5.2 (P2_S3_a); Davenport ch. 5, Montgomery-Vaughan 9.1 (P2_S3_b). A.3.1 is cited once by P2_S2_c, where Minkowski's bound is no longer used in the proof.
- References from Part II to later Parts by label: only P12.S10.R02 in P2.S5.R07a ("Theorem V is (V_{psi,401}) for every primitive psi"), a pointer.

### 9.3 Part II: blueprint corrections gathered (`results_part2.jsonl`, EVIDENCE)

- P2.S1: R05 drop roots `conj_iff`, `GlobalTheory.CompanionTheory.LatCpl.mem_F`; R06 first root `Formalism.HC.Der.frob_any`, drop `GlobalTheory.ChiLocGal.frob_any`, replace `Formalism.HC.D7.inertia_d` by `Formalism.HC.Der.inertia_d`; R07 first root `Formalism.HC.Der.splitK`. Deps: add R04 to R07, R05 to R08; drop R03 from R05 and R06, R07 from R08. Move `twistAny`, `TwistForm`, `AnyGrp.keptInXp`, `AnyGrp.exceptional_character_condition` from R12 to R11; `WinPair` out of R11a.
- P2.S2: R01, R02 origin R; R08 root `GlobalTheory.Lin.LogFree.count_le`, deps drop R01, R11, add A.2.6; `GlobalTheory.Lin.PrimesRel` from R15 to R17 or the reverse; R17 roots reordered (`UpperTheory.T3.smallOne` first), drop deps P2.S2.R03, P2.S2.R15; R17g sketch gets part (i); R17h dep R17g; R17p and R23 dep P1.S4.R08; R22 deps P2.S2.R17a and its three lemmas; `GlobalTheory.EX.NormPrimes`, `normPrimes_unconditional` to P2.S4.R02, the C18-R21 roots out of R23.
- P2.S3: R02, R04, R07 dep P1.S4.R08; R04 drop A.2.10; R06 dep A.2.6; R07 dep P2.S3.R04; R09 deps P2.S3.R08a, P2.S2.R16, drop P1.S2.R02; new lines for R10.L1 (roots `QH.real_cond`, `QH.real_decomp`, `UpperTheory.Top.realSplit`) and R11.L1 (root `QH.g_integral`; deps P2.S2.R14, P1.S1.R02, A.1.2); R10 dep P2.S3.R02.
- P2.S4: R04 roots (remove `hostOfFieldOf`, `hof_thick`; first root `false_of_three_distinct_in_window` or `dropping_proposition_holds`); deps R04 {P2.S1.R01, P2.S4.R03}, R06 {P2.S1.R01, P2.S4.R03, P2.S4.R04}, R07 {P2.S1.R01, P2.S4.R03, P2.S4.R06}; R05 deps add P2.S1.R01, P2.S4.R01a, R01b; new lines for R09.L1 to L4; R03 origin F.
- P2.S5: add the backward edges R03a -> P2.S4.R05a; R05 -> P2.S4.R01d; R05a -> P2.S4.R01d, P2.S4.R05a; R07, R08, R09 -> P2.S3.R08a.

### 9.4 Part II: candidates for a proof-level check (from the audits)

- Explicit constants NOT CHECKED by the audit `audit_P2_b.md`: P2.S2.R17l (A_9 = 46), P2.S2.R17n (C = 768), P2.S3.R03 (formula for Y_0), P2.S3.R04 (C_1, C_3, C_4), P2.S3.R06 (K_B(delta), K_delta), P2.S3.R07 (l_0 = 20000, Y_0^{(b)}, Y_0^{(c)}, 403), P2.S3.R08 (C = 403).
- Proofs repaired or on a route of their own: P2.S2.R15 (rewritten to the formal route after a major finding), P2.S3.R11.L1 (integrability by P2.S2.R14 instead of Siegel-Walfisz), P2.S4.R09.L3 (audit repair), P2.S4.R09.L1 (coupling instead of the Lean induction), the strengthened forms of origin C and R in P2_S2_a (proofs never refereed by Fable), P2.S5.R09 (Theorem C).

### 9.5 Part III: what was gathered

- Order. P3.S1.R07 uses the later P3.S1.R10l (audit repair). Direction: move the unit R07 from P3_S1_a.tex to P3_S1_b.tex after R10l (R07 is cited only in the opening of P3_S1_a and in P3_S4_c; no circularity, EVIDENCE). P3.S4.R14, R15 to be moved before R08a inside P3_S4_b.tex.
- `X''`: P3_S4_b already writes `X_{\flat\flat}` (VERIFIED: no `X''` left); P3_S4_c has a stale parenthesis "(this is the number written $X''=a/w''$ in R16 and R17)" in its conventions paragraph (VERIFIED), to delete; P3_S3 uses `X''` as the name of a free real number of a skeleton datum (22 occurrences, VERIFIED), direction: `\Xff` with one sentence saying that it is a free real number there.
- Origin marks: P3.S1.R10a, R10c, R10d to R10h: C to F (the printed proofs follow the Lean; the forms are not the published ones); R10i, R11 (a) may stay C; R10j marked R although its proof follows the formalization.
- (G1) to (G5) of P3_S1_a are an unnumbered paragraph cited like results: to number or to move to Appendix A.3.
- P3.S2.R08 Step A does not follow the Lean (`polygon_extreme_slopes : HNExtreme` is not stated in P3.S1). P3.S2.R02: the first root `CorLin` is stated but not proved in the archive (audit_P3_a, observation 5). P3.S1.R10l.L1 is of origin R, not formalized. P3.S4.R22b (dimension count) and P3.S4.R25a.L1 (b) are arguments written for the exposition, not read against the Lean.
- The five Ledger remarks: `res:P3.S4.R01e.ledger` ((X5) `LocRings`, `Formalism.WeaklyAdmissibleFiltrations.PeriodData`, `Per.*`; (X6) `NData`, `NTw`, `NAut`, `NBC`, `NExp`, `NTypes`, `NTh`, `N.LocTie`, `BcTie`, `RbarTie`, `MtParTie`, `ZN`, `ZgoodN`; (X9) `GAtP.d`, `funMod`, `HtupW`, `HtenW`, `extO`); `res:P3.S4.R08a.ledger` (records inside `Formalism.BasicNotions.Extra`: `cdScaleTie`, `dsigTie`, `LevelData`, `PiGLevel`, `PiTLevel`, `ThetaX`, `TwForms`, `LocalToGlobal₂`, `G.KapIDef`, `IdxDefs`, `DV.LamDef`, `DV.KapRBase`, `NChoice`, `NChTie`, `ThData`, `BaseLevelRowSide`, `AmbForm`, `GaugeFam`, `G.Fills`, `Levels`, `Chain`, `G.NP`); `res:P3.S4.R09a.ledger` (`IntegralHeckeForms.FullRk`, `BasisOf`, `GoodTw`, `BlochKatoReduction.Gen.psiAt`, `AvRec`, `NTw.RCG`, `NTw.Ok`, `NExp.Dat`, `ThData.xd0`; entry `Formalism.MainNotions.TwGoodAt`); `rem:P3.S4.R22c.ledger` ((F1) to (F3): `Formalism.MainNotions.freeTT_holds`, `slopeLineT_holds` (dom 271), `Formalism.L2.GlobalTheoryTheory.LemB.second_branch_all_members` (dom 212), `PI.IntegralAtBasePointLattice.integral_at_t0_lattice` (dom 87), `Formalism.L2.GlobalTheoryTheory.UnramifiedTrace.hecke_ramified_zero_all` (dom 208); predicates `FormsTwistCompatibilityFamily`, `admS`, `SecondBranchIntegralityUnderForms`, `IntegralityLevelZeroUnderForms`, `RealPlaceSecondLayerConditions`); `rem:P3.S4.R19.ledger` (`IsHCTypeU` inside `Formalism.MainNotions.S.dimPiU`). None of these Lean names was opened by me.
- References from Part III to later Parts by label (VERIFIED by script): P11.S1.R01 (P3.S4.R01e (X6), P3.S4.R02 (P11), P3.S4.R09a), P11.S4.R05 (P3.S4.R09a), P13.S6.R07 (remark after P3.S4.R18), P14.S6.R08 (budget line in the proof of P3.S4.R28), P14.S7.R01, P14.S7.R03 (opening and budget line of P3_S3), P6.S10.R01 (P3.S4.R08a), P6.S6.R43a (remark after P3.S4.R19), P7.S7.R01 (P3.S4.R01e (X9), P3.S4.R08a), P0.S1.R06 (P3.S4.R20). All stand in definitions, remarks or budget lines; none in the argument of a proof.

---

## 10. NOT YET EXAMINED

Part I, to finish the plan:

1. `P1_S5.evidence.md` lines 1 to 40 (per-unit evidence): the unit of each unread declaration of K5, their full Lean names, and any further STATEMENT-READ or INFERRED item.
2. `P1_S1.evidence.md` to `P1_S4.evidence.md`: the per-unit lines beyond the first 700 characters (the lists of K2, K3, K4 may be longer), and the per-unit lines of `P1_S2` for R01, R07 to R09, R11 to R13 and of `P1_S4` for R01, R03, R10, R11 (they did not match the search, so probably nothing is unread there; not confirmed).
3. The five Part I referee reviews `reviews/P1_S*.review.md` (they concern drafts X and Y).
4. Exact text for the DRAFT tasks: the citations of Rudin, Ahlfors, Heine-Borel in P1_S2.tex and P1_S3.tex; the citation of the Laurent behaviour of zeta in P1.S2.R09; the citation of Serre in P1.S5.R10; the remark `rem:P1.S5.chid`; the imaginary unit in the proof of P1.S1.R05.
5. P1_S3.tex: whether the growth constant of pole data is still written `C_0` (37 matches of `C_0` followed by a character were counted, contexts not read) against `\Czero` = 3 and against the `C` of P1.S2.R12 (P1_S2 L6).
6. P1_S2.tex: `S_\rho` (residue weight) against the ramp sum `S_\chi`; whether `S_\rho` occurs outside P1.S2.
7. P1_S4.tex, P1_S5.tex: co-occurrence of the bound summation variable `n` with `n=\abs A` in one unit (N5); the number of occurrences of `\ell` (N4); the sense of `\Thick` in P1_S5 (32 occurrences).
8. P1_S5.tex: the passage around the statement and the proof of R08 (proposed move); the positivity of the weights on Phi wherever the gap is used (P1_S4 E7); Step 2 of the proof of P1.S4.R05 as cited by P1.S5 (L3).
9. Lean: `Formalism.MainNotions.Lnk.char_at` (P1_S5 L6); Mathlib's `RiemannHypothesis`; the rest of the body of `UpperTheory.Comparison₂.core_gm`; the fields of `Formalism.HC.HostRaw` against (R1) to (R5); the remaining fields of `Formalism.HC.HostDer`; the roots of P14.S8.R02 (`UpperTheory.Top.every_character_of_green_v_win`, `Formalism.VW.rh_of_every`, `allChi`); the statements of Theorems C, D, V.
10. The written text of other Parts for comparison with the opening: `P14_S7_a.tex`, `P14_S8.tex`, `P2_S1_a.tex` (R03) were not opened for this purpose.
11. Which symbols of C.2 the sections P1.S4 and P1.S5 use without defining them (last row of the table in section 4), and whether Part I explains the origin marks and the "Lean" lines anywhere.
12. `results_part15.jsonl`, entries A.1.3 and the notes of A.1.1 to A.1.5 beyond title and sketch; the file `P15_S1.tex` did not exist when I looked.
13. The macro proposals of section 1 were not compiled.

Parts II and III (out of the batch): nothing beyond section 9 was decided. For Part II, the per-file task lists were not written; for Part III, no Lean was read for the Ledger closure and no page estimate was made.
