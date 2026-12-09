# Closure report: P9_S6_c (Pass 2)

Ledger remarks before: 2 (`res:P9.S6.R09.Rem`, `res:P9.S6.R11.Rem`; 2 open items carried from Pass 1).
Ledger remarks after: 2 (`res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem`, both structurally expanded via 8 new intermediate lemmas and shortened to isolate only the remaining deep internal moduli/analytic leaves).
Build: `P9_S6_c_g` (after Pass 2 referee), 38 pages (+10 from Pass 1's 28 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 344 Lean occurrences (225 unique names) verified in `decls.sqlite`; all `\cref`/`\ref` targets resolved cleanly (98 expected external labels in `label_index.tsv`); 0 backticks; 0 em-dashes.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S6.R09.Rem | Unit theorem on integral models (`GlobalTheory.KeyUnitModels.keyUnitOnModels`, 166 dom / 32,331 reach) and DVR integrality (`positivity` / bad primes) | (4) + (5) | Structural chain written in full as 3 new numbered lemmas `res:P9.S6.R09.L7` (generic chart unit + DVR extension criterion), `res:P9.S6.R09.L8` (`exists_chart_unit` via good reduction + complex boundary arcs + Siegel normal form), and `res:P9.S6.R09.L9` (`keyUnitOnModels`, valuation localisation + frame change + box powers); `res:P9.S6.R09.L1` updated to cite `L9`. Shortened Ledger remark kept for bad-prime integrality modulo the 4 deep internal moduli/arc inputs (`partI_closed`, `KeyFamUnit.famUnit`, `isUnit_thetaKeyScalar_goodReduction_chart` good-reduction step, `exists_arcData_of_badReduction_finiteExtension` / `arc_normal_form`). |
| res:P9.S6.R11.Rem | Flat eigen-line generator theorem from resolution and GAGA (`GlobalTheory.T.flat_zero_from_resolution_and_gaga`, ~450 local dom / 9,440 reach) | (4) + (5) | Full chain written out as 5 new numbered lemmas `res:P9.S6.R11.L9` (`familyUnif_of_laws`), `res:P9.S6.R11.L10` (`exists_unit_analytic_function` / `anUnit` + `analytic_type_definition`), `res:P9.S6.R11.L11` (`eigen_lattice_vector_bundle`), `res:P9.S6.R11.L12` (`eigen_frames_analytic`: resolution `A.9.1`, SNC boundary extension via logarithmic Hodge-Gram bounds, complex GAGA `A.9.2`, proper descent), and `res:P9.S6.R11.L13` (`wedge_eigen_line_generator`, `frame_functions_flat_agree`, `flat_zero_from_resolution_and_gaga`); `res:P9.S6.R11.L5b` updated to cite `L13` and assume `A.9.1`, `A.9.2`, and the shortened `R11.Rem`. Shortened Ledger remark kept ONLY for the 2 deep internal analytic/moduli cones (`GlobalTheory.familyUnif_of_laws` [89 dom, 4,286 cone] and `GlobalTheory.T.hodge_gram_bound_near_boundary` [5 dom, 8,283 cone]). |

## CHANGED OR ADDED RESULTS

- `res:P9.S6.R09.L7` -- added: key invariant on the generic open chart (`exists_unit_thetaKeyRule_open_model_chart` / `exists_unit_open`) and Krull/DVR extension criterion (`extend_of_integral_at_dvr`).
- `res:P9.S6.R09.L8` -- added: invertible chart sections via good reduction and boundary arcs (`exists_chart_unit`, `integral_of_arcs_and_goodReduction_points`, `not_pole_of_bounded`, `norm_bounds`).
- `res:P9.S6.R09.L9` -- added: unit theorem on integral models of unitary moduli schemes (`thetaKeyScalar_isUnit_on_integralModels`, `keyUnitOnModels`, `unitAt_valuation`, `unitAt_local`).
- `res:P9.S6.R09.L1` -- changed (proof only): now cites `\cref{res:P9.S6.R09.L9}` instead of `\cref{res:P9.S6.R09.Rem}` for the unit theorem on integral models.
- `res:P9.S6.R09.Rem` -- changed: rewritten concisely around the 4 remaining internal moduli/arc leaves now that `R09.L7`--`L9` + `R09.L1` put the complete structural proof chain on the page.
- `res:P9.S6.R11.L9` -- added: universal complex family uniformisation of unitary PEL moduli (`familyUnif_of_laws`, `thetaUnifAV_of_laws`, `familyUnif_of_thetaUnif`).
- `res:P9.S6.R11.L10` -- added: Hodge-normalised flat analytic unit on complex framed points (`exists_unit_analytic_function`, `anUnit`, `analytic_type_definition`, `uniformised_eigen_frame_two`).
- `res:P9.S6.R11.L11` -- added: locally free eigenlattices on irreducible moduli components (`eigen_lattice_vector_bundle`, `isVBOn_eig_genFib`).
- `res:P9.S6.R11.L12` -- added: algebraic eigen-line generator via resolution and GAGA (`eigen_frames_analytic`, `extendsUnitAt_resolution`, `flat_unit_along_families`, `exists_unit_extension_of_bdryChart`, `gaga_rat`, `gaga_rat_C`, `proper_model_generic_fibre_compare`).
- `res:P9.S6.R11.L13` -- added: flat eigen-line generator theorem from resolution and GAGA (`flat_zero_from_resolution_and_gaga`, `wedge_eigen_line_generator`, `frame_functions_flat_agree`).
- `res:P9.S6.R11.L5b` -- changed: statement now assumes `\cref{res:A.9.1}`, `\cref{res:A.9.2}`, and `\cref{res:P9.S6.R11.Rem}` (replacing the opaque reference to an unproved `FlatLineGenerator` in `R11.Rem`); proof now cites `\cref{res:P9.S6.R11.L13}`.
- `res:P9.S6.R11.Rem` -- changed: shortened cleanly to isolate only `GlobalTheory.familyUnif_of_laws` and `GlobalTheory.T.hodge_gram_bound_near_boundary`.

## STILL OPEN

- `res:P9.S6.R09.Rem`: integrality of the key-formula invariant at discrete valuations (item (i)); reduced on the page in `R09.L1` and `R09.L7`--`R09.L9`, leaving four internal moduli and Iwasawa/arc constructions (`GlobalTheory.partI_closed`, `GlobalTheory.KeyFamUnit.famUnit`, internal good-reduction ampleness `GlobalTheory.GoodPol.relAmple_of_generic` inside `isUnit_thetaKeyScalar_goodReduction_chart`, and `GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension` [33 dom] / `GlobalTheory.ArcNormal.arc_normal_form` [48 dom]; total cone `3,731` for `key_integral`, `32,331` for `keyUnitOnModels`).
- `res:P9.S6.R11.Rem`: two deep internal inputs remaining under `flat_zero_from_resolution_and_gaga` after writing the chain `R11.L9`--`L13`: (i) `GlobalTheory.familyUnif_of_laws` (89 dom, transitive cone `4,286`: complex Appell--Humbert/theta uniformisation of the universal family over $X_o(\C)$ via `thetaUnifAV_of_laws` and `familyUnif_of_thetaUnif`), and (ii) `GlobalTheory.T.hodge_gram_bound_near_boundary` (5 direct dom, transitive cone `8,283`: two-sided polynomial-in-$\abs{\log\norm{z_i}}$ Hodge-Gram determinant bounds near SNC boundary charts of `BdryChart`).

## APPENDIX A REQUESTS

- **Poisson summation formula (form used in `res:P9.S6.R09.L6`, carried from Pass 1).** Let $g \ge 1$, let $\Lambda = B \Z^g \subset \R^g$ be a lattice with $B \in \GL_g(\R)$, $\Lambda^* = B^{-\mathsf{T}} \Z^g$ its dual lattice, and $f(v) = \exp(-\pi\abs{v}^2)$. Then for every $w \in \R^g$ the series below converge absolutely and $\sum_{\lambda\in\Lambda} f(\lambda + Bw) = \abs{\det B}^{-1} \sum_{\mu\in\Lambda^*} \exp(-\pi\abs{\mu}^2) e^{2\pi\mathrm{i} \mu\cdot Bw}$; in particular $\sum_{\lambda\in\Lambda} \exp(-\pi\abs{\lambda + Bw}^2) \le \abs{\det B}^{-1} \sum_{\mu\in\Lambda^*} \exp(-\pi\abs{\mu}^2)$. Reference: E. M. Stein and G. Weiss, *Introduction to Fourier Analysis on Euclidean Spaces*, Princeton University Press, Chapter VII, Section 2 (Poisson summation formula), and Chapter I (Fourier transform of the Gaussian). The formalization proves the inequality from scratch (`GroundTheory.Heights₂.Heights.GaussPoissonBound.proof`).
- **Reflexive lattices over Noetherian normal domains (form used in `res:P9.S6.R11.L7` and `res:P9.S6.R09.L7`(ii), carried from Pass 1 and extended).** Let $A$ be a Noetherian integrally closed domain with fraction field $K$, $V$ a finite-dimensional $K$-vector space, and $M \subseteq V$ a finitely generated $A$-submodule spanning $V$ which is a projective $A$-module. Then $M = \bigcap_{\mathfrak{q}} M_{\mathfrak{q}}$ (intersection inside $V$ over all prime ideals $\mathfrak{q}$ of height one); equivalently, for a Krull domain (in particular a Noetherian normal domain) $A$, $A = \bigcap_{\mathfrak{q}} A_{\mathfrak{q}}$, and $y \in V$ lies in $M$ as soon as for every height-one prime $\mathfrak{q}$ there is $s \in A \setminus \mathfrak{q}$ with $sy \in M$. Reference: N. Bourbaki, *Commutative Algebra*, Chapter VII (Divisors), \S4 (reflexive modules over Krull domains), no. 2; and Ch. VII, \S1 (Krull domains). The formalization proves the versions used here (`PositivityTheory.HtPt.Gc.test_incl`, `GlobalTheory.isIntegral_of_forall_mem_discreteValuationSubring`).

## REQUESTS TO OTHER FILES

- `P15_S9.tex`, `res:A.9.11`: noted in Pass 1 for auditor completeness (no change needed).
- `P16_S13_a.tex`, `P16_S15.tex`: reference tables citing `res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem` can now note the refined declaration counts/roles of the shortened remarks after Pass 2.
- None otherwise.

## EDITORS' ITEMS

- No open editors' items or unrepaired audit items existed for `P9_S6_c` after Pass 1; none dismissed.
