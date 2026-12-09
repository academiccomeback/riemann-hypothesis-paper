# ED12_a editorial pass (2 Dec 2026): P12_S7, P12_S8_a

Files edited in place: `paper/tex/sections/P12_S7.tex` (CRLF kept), `paper/tex/sections/P12_S8_a.tex` (LF kept). Evidence: section "EDITORIAL, 2 DEC 2026" appended to `P12_S7.evidence.md` and `P12_S8_a.evidence.md`. Builds: `P12_S7_ed2` (19 pages) and `P12_S8_a_ed2` (12 pages), each 0 undefined control sequences, 0 multiply defined labels; every \cref in both files resolves to a label in some section file.

## APPENDIX A CITATIONS

**P12_S7**

- `res:A.11.10` (Kato's Euler system for ordinary newforms of odd weight): **cited** at
  - proof of `res:P12.S7.R07` (first sentence): "Kato's theorem on the Euler system of zeta elements of a modular form in the form \cref{res:A.11.10}", with the identification (N1)--(N4) = conditions (i)--(iii) of `res:A.11.6`, (S1)--(S3) = those of A.11.10, and "Kato Euler system" (c) = its conclusion; the bibliographic parenthesis is shortened to "Kato; Scholl; Rubin for the passage ...; references with \cref{res:A.11.10}".
  - `rem:P12.S7.R07.ledger`: "a classical result in the form stated, \cref{res:A.11.10}"; the full title of Asterisque 295 is dropped there (kept as "K. Kato, Asterisque 295, 2004").
  - proof of `res:P12.S7.R01.L1`: "Applying \cref{res:P12.S7.R07} (Kato's theorem in the form \cref{res:A.11.10})".
  - Check: (N1)+(N2) are A.11.6 (i), (N3) is (ii), (N4) is (iii); (S1)--(S3) agree with the entry; the entry's conclusion is the Lean `GlobalTheory.Ord2.ES` (via `Tame`), which includes continuity of Y. Hypotheses at the place of use in R01.L1 ((N1)--(N4) for (i,S,B_0,W') and (S1)--(S3), established just before) are those of the entry.
  - Not cited at the ingredient citations of Kato in the proofs of L1b, L1c, L2, L3 (Hecke projection, Siegel-unit / Eisenstein input, norm relations, reciprocity law): these are ingredients of Kato's construction, which A.11.10 does not state.

**P12_S8_a**

- `res:A.5.32` (Weil representation of SL_2 x GL_2(E) attached to a quadratic-theta datum): **cited** in the proof of `res:P12.S8.R00a.L4`, part (a): "Part (a) is \cref{res:A.5.32} with psi the standard character of A_F/F"; the Weil 1964 / Jacquet--Langlands parenthesis shortened to the names and "references with \cref{res:A.5.32}". Every clause listed in L4 (a) is a clause of the entry (checked against the Lean structure `UpperTheory.ConvolutionTheory.R2.Weil`); the eta of L4 (a) is eta_{E/F} (Lean `IsQuadCharOf`, `η_sq`, `η_norm`).
- `res:A.12.14` (twisted GL_2(A_Q)-periods over an imaginary quadratic field): **cited** in the proof of `res:P12.S8.R00a.L4`, part (b): "Part (b) is \cref{res:A.12.14} (b)", and the sentence on the formalization's normalisation now ends "a positive multiple of the classical period by \cref{res:A.12.14} (b)" (with "upsilon being the Haar probability measure of Zhat^x"); the HLR / Flicker parenthesis is shortened to the names and "references with \cref{res:A.12.14}". The hypotheses of L4 (b) match the entry (Lean `AsaiNV`: `Dat ℚ M` makes M imaginary quadratic, `ConjInv` is the common-Satake hypothesis, `CenN` the central character, `UMeas` the Haar probability of Zhat^x, `Meas` a Haar measure on SL_2(A_Q) with fundamental domain, `Per` the integral of (b)).

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P12_S7 | P15_S11 (pass 1) | once the Kato entry exists, let the Comparison line of res:A.11.6 cite it | not for this file | The Comparison line is in P15_S11.tex (Appendix A, not editable in this job). The P12_S7 side (citing the entry) is done under list A. |

(P12_S8_a: no requests.)

## CHANGED RESULTS

res:P12.S7.R07 -- printed statement unchanged; the definition (c) "Kato Euler system" that it uses now requires the map Y to be continuous (Lean `GlobalTheory.Ord2.Tame`: `Continuous Y`; also required by res:A.11.6 and res:A.11.10), so its meaning now matches `GlobalTheory.Ord2.ZetaUr` exactly.

## LEFT FOR THE CHIEF EDITOR

1. P15_S11.tex, Comparison line after `res:A.11.6`: still cites "K. Kato, Asterisque 295 (2004), §14; citation from memory" and points only to `res:P12.S7.R07,res:P12.S7.R01`. Suggested: "In \cref{res:P12.S7.R07,res:P12.S7.R01}, Kato's Euler system (\cref{res:A.11.10}) yields this system ...", dropping the section number (request of the P15_S11 editor; the closure file `reviews/closure/P12_S7.closure.md` asks the same).
2. Two small fidelity repairs made in P12_S7 while checking A.11.10 against the text (both Lean-confirmed, recorded in the evidence file): (c) "there exist a continuous map Y" (the earlier text omitted continuity, which res:A.11.6 needs in the proof of res:P12.S7.R01.L1); (S2) now defines W' := W ⊗ χ_ℓ^{-i}(det W)^{-1}χ, which the condition used without definition. The route lemma res:P12.S7.R07.L2 (b) still says "satisfies the tame Euler-system relations (1)--(4) of res:A.11.6" without naming continuity of the Y there. Its Lean root `UpperTheory.Kd.K4.kato_eulerSystem_integrality` (statement `UpperTheory.V.Z.Kato.Joint.KatoEulerSystemIwasawaClassStatement`) concludes `GlobalTheory.KZ.Sys`, whose `Tame` conjunct includes `Continuous Y`, so the route is consistent with the Lean; R07 rests on A.11.10 as a classical theorem, so its proof is complete by citation. A writer may make "continuous" explicit in L2 (b) (I did not, to keep the printed statement of L2 untouched in an editorial pass).
3. Any finished video built from Part XII should be checked against these wording changes (no statement of P12_S8_a changed; in P12_S7 only the definition (c) gained "continuous").
