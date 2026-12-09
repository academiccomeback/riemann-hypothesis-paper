# Editorial pass ED4_ab (2 Dec 2026)

Files: `P4_S3_a.tex`, `P6_S9_b.tex`, `P11_S2_e.tex`, `P11_S4_a.tex` (briefs in `build/scratch_appx/edit_for/`). None of the four briefs has a list C.
Changed: `P4_S3_a.tex`, `P6_S9_b.tex`, `P11_S4_a.tex` (each with an "EDITORIAL, 2 DEC 2026" section appended to its evidence file). `P11_S2_e.tex` is unchanged.
Builds (`<key>_ed2`): P4_S3_a, P6_S9_b, P11_S4_a all with 0 undefined control sequences and 0 multiply defined labels; every undefined reference is to a label that exists in another section file (checked label by label). Line ends kept (P4_S3_a LF; P6_S9_b and P11_S4_a CRLF).

## APPENDIX A CITATIONS

**P4_S3_a**: list A empty.

**P6_S9_b** (all at `res:P6.S9.R06.L14`, proof):
- `res:A.1.15`: cited in Step 1 ("Von Neumann's theorem that $\bar A^\ast\bar A$ is self-adjoint, and the commutation of $\sigma_\tau(g_\tau)$ with its spectral projections: `res:A.1.15`, with $T=\bar A$ and $U=\sigma_\tau(g_\tau)$"), replacing the Reed--Simon reference. The extra hypothesis $U(\operatorname{dom}T)=\operatorname{dom}T$ holds and is now said in the text (the domain of the closure is $\sigma_\tau$-stable, and $\sigma_\tau(g_\tau)^{-1}=\sigma_\tau(g_\tau^{-1})$); the norm condition is the unitarity of $R$.
- `res:A.6.24`: cited, (a) at both uses of Schur's lemma (Steps 1 and 3), (b) at the double commutant theorem (Step 3). Part (c) (Poulsen) is not used in this file.
- `res:A.6.25`: cited, (a) at G\aa rding's theorem in Step 1 and ("loc. cit.") at the approximate identity, for the right translations of $\U(V_\tau)$ on $L^2(\Gamma\backslash G)$. Parts (b)--(e) are not used in this file.

**P11_S2_e**: list A empty.

**P11_S4_a**:
- `res:A.4.44` (Skolem--Noether): cited at `res:P11.S4.R10.L12`, proof step (b)(iii). The endomorphism there is $\mathbb k$-linear and unital over a field, as the entry requires.
- `res:A.11.9` (Grothendieck's pro-representability): cited at `res:P11.S4.R10.L2`, proof of (i), replacing "Seminaire Bourbaki, expose 195, 1960". Its hypotheses (i)--(iii) are ($\alpha$), ($\beta$) and the finiteness of $\mathcal F(\F)$ (derived in the proof from ($\gamma$)), and its conclusion is the module of relations of the proof. The square-matrix refinement stays in the proof, as the Appendix writer noted.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P4_S3_a | P14_S2_c (pass 2) | the `res:A.4.1`, `res:A.4.3` premises of `res:P4.S3.R11d` (a) are not needed (`nonempty_hFrame`) | applied | Premise "Assume global class field theory (A.4.1) and quadratic reciprocity/Hasse norm properties (A.4.3)" removed from (a): `GlobalTheory.nonempty_hFrame` has no such hypothesis, and the product formula (`quadraticChar_product_formula_CM_host` = `EtaProduct.eta_product_formula`) and the character extension (`exists_unitary_char_of_open_subgroup_and_hom`) are proved in the Lean. To keep the proof complete, its two attributions were corrected: the product formula now comes from quadratic reciprocity for the Jacobi symbol mod $d$ through $\mathrm N_{F/\Q}$ (`res:A.1.7`; `res:A.4.3` does not state it), and the extension from an open subgroup from the divisibility of $S^1$ (instead of `res:A.4.1`). |
| P6_S9_b | P6_S6_a (pass 1) | `res:P6.S9.R06.D1.rem` may drop any statement that (H2), (H11) are undefined | already satisfied | The remark states what (H2), (H11) say and that they are not used; nothing says they are undefined. |
| P6_S9_b | P6_S6_a (pass 2) | D1 (c): cite `res:P6.S6.R08.D1` (d) (W5), (W6) for coset vectors; row conditions: cite (e) | applied | (c) cites (d), (W5), (W6); "row conditions on $\mathcal V$" glossed as "$\mathcal V$ is a row volume, `res:P6.S6.R08.D1` (e)". Checked: the Lean `Vol.IsRow` (fields `row`, `top`, `unip`) is the row volume of (e). The remark also points to `res:P6.S6.R08.D1` (a)--(e) for the axioms. |
| P11_S2_e | P11_S4_b (pass 1) | local Theorems B (320) and C (25) of `res:P11.S4.R04.L4` have no unit in Part XI section 2 | obsolete | Superseded by the pass-2 item: `res:P11.S4.R04.L4` with `res:P11.S4.R04.L7`--`L10` (P11_S4_b) now states and proves Theorems B and C. Nothing in P11_S2_e says they are open. |
| P11_S2_e | P11_S4_b (pass 2) | only inner Wach-arc admissibility, alternating arc lifting, Wach-lattice Steps I--III remain for a deeper reconstruction | not for this file | A blueprint decision on new Part XI section 2 units, which would feed P11_S4_b. None of the named declarations (`admissible_ranks_of_CMDatum`, `arc_proposition_alternative`, `local_lemmas_of_literature`, `frobenius_lift_lemmas_of_admitted`, `lemmaGs_rec`, `dual_lemma_of_admitted`, `lemmaDN0_L`, `steps6_of`, `rhoLift_of_Adm`) is used by this chunk (Theorem A, `res:P11.S2.R25`). If such units are planned, they need a writer, with these entry points. |
| P11_S4_a | P14_S2_m (pass 1) | `res:P11.S4.R10` (B)(d): cite the Galois--Hodge data of `res:P14.S2.R31l.L4` (relations in `res:P14.S2.R31l.L7`) | applied | (d) now says "that is, $D$ has Galois--Hodge data for it (the clauses (i) to (iv) of `res:P14.S2.R31l.L4`, with the local relations of `res:P14.S2.R31l.L7`)". Lean: the hypothesis of `ExportClose.exportAt_of_bundles_alt` is `UpperTheory.GalS.GalHodgeN D G.wd`. This matches `res:P14.S2.R28` (ii). |
| P11_S4_a | P14_S2_m (pass 2) | same item, carried forward | applied | Same edit as the pass-1 item. |
| P11_S4_a | P3_S4_a (referee 2) | `res:P11.S4.R10.L1` (a): $\cO_\iota$ is not finite over $\cO^0_\iota$; (b): $\varkappa_\iota$ has open kernel; cite `res:P3.S4.R01e` (X6)(i) for missing fields | applied | (a): "each injective over the previous one, ..., (so $\cO_\iota$ is not finite over $\cO^0_\iota$), $\cO_{\iota,c}$ finite over $\cO_\iota$". (b): "with open kernel" replaces "continuous". A sentence after (e) points to `res:P3.S4.R01e` (X6)(i). Lean `Formalism.BasicNotions.NTw` was read field by field (`O_inj`, `O_l`, `resO_ac`, `O_complete`, `Ok_inj`, `Ok_fin`, `delta_open`, ...). No proof uses the dropped finiteness. |

## CHANGED RESULTS

res:P4.S3.R11d — (a): the premise "Assume global class field theory (A.4.1) and quadratic reciprocity/Hasse norm properties (A.4.3)" removed (not a Lean hypothesis); the proof's attributions were corrected accordingly
res:P11.S4.R10.L1 — (a): $\cO_\iota$ only injective over $\cO^0_\iota$ and $\cO_{\iota,c}$ finite over $\cO_\iota$ (was "each injective and finite over the previous one"); (b): $\varkappa_\iota$ has open kernel (was "continuous"); pointer to `res:P3.S4.R01e` (X6)(i)
res:P11.S4.R10 — (B)(d): the Hodge--Tate condition is unfolded by citation to `res:P14.S2.R31l.L4`, `res:P14.S2.R31l.L7`; no change of mathematical content
res:P6.S9.R06.D1 — cross-references only (to `res:P6.S6.R08.D1` (d), (e)); no change of content

## LEFT FOR THE CHIEF EDITOR

1. `P14_S2_c.tex`, proof of `res:P14.S2.R03.L5`, Step 3: "Whereas `res:P4.S3.R11d` (a) cites `res:A.4.1,res:A.4.3`, neither hypothesis is needed: ..." is now stale, since (a) no longer assumes them. The sentence can be cut back to the argument itself. That file is not in this job.
2. Lines 144 and 221 of the older part of `P4_S3_a.evidence.md` still describe the product formula as "reduced to `res:A.4.3`". The appended EDITORIAL section supersedes them; evidence history was not rewritten.
3. Name collision: `res:P11.S2.R25` is titled "Local Theorems A and C" (as in the blueprint), while `res:P11.S4.R04.L4` (b) is "Local Theorem C, constant 25". The printed R25 proves the Theorem A form, with a constant $C$. Retitling R25 changes a printed title and the blueprint line, so it was not done here.
4. The P11_S4_b request to reconstruct the inner Wach-arc and Wach-lattice items in Part XI section 2 is a blueprint decision (see the REQUESTS table).
5. `res:P4.S3.R11d` still lists "$p_{de}\equiv p'_{de}\equiv1\pmod{15}$" among its assumptions. In the Lean this is a field of the host (`H.pde_mod`), so the assumption always holds. It is harmless and was not part of any request, so it was left unchanged.
