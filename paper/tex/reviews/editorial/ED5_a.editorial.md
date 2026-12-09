# ED5_a editorial pass, 2 Dec 2026

Files: `P5_S2_a.tex`, `P5_S2_b.tex`, `P5_S3.tex` (all three changed; all three built with 0 undefined control sequences and 0 multiply defined labels).

## APPENDIX A CITATIONS

- **P5_S2_a**: no entry in list A.
- **P5_S2_b**: no entry in list A.
- **P5_S3, `res:A.4.40`**: cited in the proof of `res:P5.S3.R13`, at four places: the opening sentence ("local uniqueness of unimodular lattices over unramified quadratic extensions (`res:A.4.40`) and Landherr's Hasse principle (`res:A.4.3`)"); the congruence of every unimodular hermitian matrix over $\cO_{E,\fp}$ with $I_M$ (part (b)); the $\U(h_\fp)$-orbit of $\cO_{E,\fp}^M$ (part (c)); "$L_0$ lies in the genus of $I_M$" (part (d)). Hypotheses match:
  - $E$ is an unramified CM field, so every $E_\fp$ is unramified over $F_\fp$ or split (`res:P5.S3.R01.L1`);
  - "unimodular" ($L^\vee=L$) is the entry's "self-dual";
  - the file's genus (a global $g_P$ with $g_P(L_{(P)})=L'_{(P)}$ for every maximal $P\subset\cO_E$) is the form in the last sentence of (d). The Lean `PI.UG.SameGenus` and `Formalism.HermitianLatticesTheory.SameGenus` have the same body.

  An audit repair earlier today had already cited the entry in the proof of `res:P5.S3.R05.L2` ((a), (b)). I left that citation as it was.

  **Not cited** in the proof of `res:P5.S3.R06`. Two sentences there say "local uniqueness for unimodular lattices in ranks $1$ and $M$" to get $\mathrm{fib}_\fp=1$, $\psi_\fp=1$ and $\lambda_\fp=1$ at $\fp\notin Z$. What they use goes beyond the entry:
  - uniqueness at the localisation $L_{(\fp)}$ with *global* unitary elements, and uniqueness of the cut classes of `res:P5.S3.R05.L2`; this also needs `res:A.4.4` (b);
  - the fact that the densities depend only on the completion.

  The entry is a statement about completions. Citing it bare there would overstate what it gives.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P5_S2_a | P7_S7_e (pass 1) | the proof of R12 says the formalization proves $\nabla_\Z=\Delta_\Z^\vee$ by divided-power extractions; point to `res:P7.S7.R40.L20` (d)--(f) | applied | The closing parenthesis of the proof of (a) now cites `res:P7.S7.R40.L20` (d)--(f). Its part (f) with $\mathsf O=\Z$ is $\nabla_\Z=\Delta_\Z^\vee$. Same setting ($\mathsf n\le\mathsf h$, $\nu$ non-increasing, same $\nabla$, $\Delta$, $\mathrm{hw}_\nu$). No circularity: no P7_S7 file cites R12 or R15. |
| P5_S2_a | P13_S2_a (pass 1) | the Fock adjoint in `res:P5.S2.R15.rem` should read $Q(g^{-1}(g^{-1})^\ast X)$, not $Q((g^{-1})^\ast g^{-1}X)$ | applied | Confirmed by Lean `GlobalTheory.JetBlock.fockF_rowAct` (`fockF (rowAct g f) (rowAct g f) = fockF f (rowAct (g * gᴴ) f)`), `FockRowAdj` and `rowAct` (= $P(gX)$). The conclusion is unchanged: both products are $I$ for unitary $g$. |
| P5_S2_b | P7_S6_c (pass 1, optional) | R28: when $\sigma_{\mathsf n}=\lambda_N$, $\iota$ is the standard raising map (Step 4 of `res:P7.S6.R15.L7`), so br can be the standard branching map | applied (in part) | Added one unnumbered paragraph after the proof of R28. It says that for $\mathsf n\ge1$ and $\sigma_{\mathsf n}=\lambda_N$, $\iota=\iota_{\lambda,\sigma}$ on $\nabla_\C(\sigma)$; that $b_{\lambda,\sigma}$ is adjoint to it on $\nabla_\Q$; and that $b_{\lambda,\sigma}(\Delta_\Z(\lambda))\subseteq\Delta_\Z(\sigma)$, all from L7. The claim "br can be taken to be $b_{\lambda,\sigma}$" is not printed. It needs an argument written in neither file, and the Lean does not go that way (`brOneIsBr` proves `IsBr` directly). |
| P5_S2_b | P13_S2_a (pass 1) | keep the identity $\langle S,S\rangle_\lambda=\dim\int_{\U(N)}\abs{S}^2$ displayed in the proof of R22 | already satisfied | Still displayed at the end of the proof. |
| P5_S2_b | P13_S2_b (pass 1) | Steps 2--5 of the proof of R18 are cited by number; R19's proof gives "interlaced ⇒ lower triangular" | already satisfied | Numbering and content of Steps 1--5 unchanged; the citations of Step 3, 4 and 5 in `P13_S2_b.tex` match. The proof of R19 still has the lower-triangularity argument. |
| P5_S2_b | P7_S6_c (pass 2) | carry-forward of the optional R28 item | already satisfied | Covered by the pass-1 edit. The other parts of this carry-forward are for `P7_S6_b.tex` and `P14_S4_f.tex`, not this file. |

## CHANGED RESULTS

none

(No printed statement of a numbered result changed. In the proof part of the remark `res:P5.S2.R15.rem`, one intermediate identity was corrected; the remark's conclusion is unchanged.)

## LEFT FOR THE CHIEF EDITOR

1. **`P5_S3.tex`, proof of `res:P5.S3.R06`.** The phrase "local uniqueness for unimodular lattices in ranks $1$ and $M$" appears twice there and carries no citation. A writer could reword the passage so that it goes through `res:A.4.40` (b), (c), `res:A.4.4` (b), and the remark that $\alpha_\fp$ depends only on $L\otimes\cO_{K_\fp}$; `res:P5.S3.R05.L2` already uses that route. A bare `\cref{res:A.4.40}` would not cover what is used there.
2. **`P5_S2_b.tex`, `res:P5.S2.R28`.** P7_S6_c's editor proposed the stronger statement "br may be taken to be $b_{\lambda,\sigma}$". It is true on $\Delta_\C(\lambda)$, by the two adjunctions, the rationality of $\mathrm{br}$ on $\nabla_\Q(\lambda)$ and non-degeneracy. It is not needed by any proof I saw, so I did not write it out.
3. **Forward pointers added.** The two cross-references added today (`res:P7.S7.R40.L20` in `P5_S2_a`, `res:P7.S6.R15.L7` in `P5_S2_b`) point forward into Part VII. Both sit in remarks about the formalization or after a proof, not in any argument of Part V.
