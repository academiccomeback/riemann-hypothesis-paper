# Closure report: P9_S6_c

Ledger remarks before: 2 (5 items). Ledger remarks after: 2 (1 item each, rewritten). Build: `P9_S6_c_close`, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all undefined references are labels of the label index; all 160 Lean names in the file exist in the declaration index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S6.R09.Rem | (i) integrality of the key-formula invariant at every discrete valuation (bad primes); Lean `PositivityTheory.HtPt.Kftwo.key_integral` | (5) | Still open. Remark rewritten: the input stated in mathematics; the reduction (squaring through an auxiliary host, moduli point of level good at all primes, complete DVR, identification of the model through its generic fibre by A.9.7(e), valuation-ring argument) now written precisely in the proof of `res:P9.S6.R09.L1`; what remains is the unit theorem on integral models (`GlobalTheory.KeyUnitModels.keyUnitOnModels`, about 170 declarations) with its three chart inputs named. |
| res:P9.S6.R09.Rem | (ii) L^2-to-L^infinity Gaussian Parseval--Poisson theta bound; Lean `GroundTheory.Heights₂.Heights.ThetaBound.full` | (4) | Written: new `res:P9.S6.R09.L6` with full proof (Parseval, Gaussian integral, Cauchy--Schwarz split, Poisson summation, dual-lattice minimum, shell/packing count, constants); cited in the proof of `res:P9.S6.R09.L2`. |
| res:P9.S6.R11.Rem | (i) integral chart exact-sequence inclusion for the Hodge--Tate sandwich; Lean `GlobalTheory.T.chart_sequence_holds`, `hodge_tate_free_flag_lattice_lower/upper` | (4) | Written: new `res:P9.S6.R11.L7` (commutative-algebra core of `PositivityTheory.HtPt.Gc.chart_ii`, full proof); proof of `res:P9.S6.R11.L5` rewritten at the place of use (chart lattices, projectivity, test data from a centred valuation and A.9.11(a), `ht_mem_span`); hypothesis removed from the statement of `res:P9.S6.R11.L5`. |
| res:P9.S6.R11.Rem | (ii) Noetherian stratification and torus bounds for semi-abelian Lie lattices; Lean `GlobalTheory.T.semiabelian_lie_metric_height` | (4) | Written: new `res:P9.S6.R11.L8` with a structured four-step proof (Noetherian induction; finite normal cover with split torus and Lie injectivity; compactness of Gram matrices; transfer at number-field points); cited in the proof of `res:P9.S6.R11.L2`. |
| res:P9.S6.R11.Rem | (iii) flat eigen-line generator theorem from resolution and GAGA; Lean `GlobalTheory.T.flat_zero_from_resolution_and_gaga` | (5) | Still open. Remark rewritten to contain only this item, stated in words, with entry points and sizes (about 450 declarations). |

## CHANGED OR ADDED RESULTS

- res:P9.S6.R09.L6 -- added: mean square and pointwise size of theta functions with half-integral characteristics (Lean `ThetaBound.full`).
- res:P9.S6.R11.L7 -- added: inclusion of lattices tested at valued points over p (stronger, abstract form of `PositivityTheory.HtPt.Gc.chart_ii`; it drops the unused hypothesis κ | p^R and replaces the Hodge--Tate point by the inclusion φ(κ)N ⊆ O·ι(M') that `chart_ii` derives from it).
- res:P9.S6.R11.L8 -- added: uniform comparison of a Lie metric on toric parts (Lean `GlobalTheory.T.semiabelian_lie_metric_height`).
- res:P9.S6.R11.L5 -- changed: the hypothesis "integral chart exact-sequence theorem (Ledger)" removed (now proved via res:P9.S6.R11.L7); the remaining hypothesis is A.9.11 as in the Lean root `exists_sandwich_of_hodge_tate_free` (which takes `FarguesHodgeTate`).
- res:P9.S6.R11.L5b -- changed (cross-reference only): "\cref{res:P9.S6.R11.Rem}(iii)" now "\cref{res:P9.S6.R11.Rem}"; no mathematical change.

## STILL OPEN

- res:P9.S6.R09.Rem; integrality of the key-formula invariant at every discrete valuation (equivalently, the unit theorem for the key invariant on integral models of unitary moduli schemes); Lean entry points `PositivityTheory.HtPt.Kftwo.key_integral`, `PositivityTheory.HtPt.Kftwo.key_isUnit` (reduction, written in the proof of R09.L1, about 50 declarations), `GlobalTheory.T.thetaKeyScalar_isUnit_on_integralModels` = `GlobalTheory.KeyUnitModels.keyUnitOnModels` (about 170 declarations in its subtree; chart inputs `GlobalTheory.T.exists_unit_thetaKeyRule_open_model_chart`, `GlobalTheory.ArcNormal.arc_normal_form` (48), `GlobalTheory.ArcReg.not_pole_of_bounded`, `GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart`, `GlobalTheory.GenExt.extend_of_integral_at_dvr`, `GlobalTheory.T.exists_generatingFrame_unit_change_to_chart`) plus shared moduli infrastructure (`GlobalTheory.partI_closed`).
- res:P9.S6.R11.Rem; the flat eigen-line generator theorem (`FlatLineGenerator`) from resolution and GAGA; Lean entry points `GlobalTheory.T.flat_zero_from_resolution_and_gaga`, `GlobalTheory.CompanionTheory.Ar.Flat.A0.flat_zero_of_resolution_gaga`, `GlobalTheory.familyUnif_of_laws` (89), `GlobalTheory.T.exists_unit_analytic_function`, `GlobalTheory.T.eigen_lattice_vector_bundle`, `GlobalTheory.T.eigen_frames_analytic` (238), `GlobalTheory.T.wedge_eigen_line_generator` (48), `GlobalTheory.T.frame_functions_flat_agree` (34); about 450 declarations.

## APPENDIX A REQUESTS

- **Poisson summation formula (form used in res:P9.S6.R09.L6).** Let g ≥ 1, let Λ = B Z^g ⊂ R^g be a lattice with B ∈ GL_g(R), Λ* = B^{-T} Z^g its dual lattice, and f(v) = exp(-π|v|^2). Then for every w ∈ R^g the series below converge absolutely and Σ_{λ∈Λ} f(λ + Bw) = |det B|^{-1} Σ_{μ∈Λ*} exp(-π|μ|^2) e^{2πi μ·Bw}; in particular Σ_{λ∈Λ} exp(-π|λ + Bw|^2) ≤ |det B|^{-1} Σ_{μ∈Λ*} exp(-π|μ|^2). (The Gaussian f equals its Fourier transform.) Reference: E. M. Stein and G. Weiss, *Introduction to Fourier Analysis on Euclidean Spaces*, Princeton University Press, Chapter VII, Section 2 (Poisson summation formula), and Chapter I (Fourier transform of the Gaussian). The formalization proves the inequality from scratch (`GroundTheory.Heights₂.Heights.GaussPoissonBound.proof`).
- **Reflexive lattices over Noetherian normal domains (form used in res:P9.S6.R11.L7).** Let A be a Noetherian integrally closed domain with fraction field K, V a finite-dimensional K-vector space and M ⊆ V a finitely generated A-submodule spanning V which is a projective A-module. Then M = ∩_{q} M_q (intersection inside V over all prime ideals q of height one); equivalently, an element y ∈ V lies in M as soon as for every height-one prime q there is s ∈ A \ q with s y ∈ M. Reference: N. Bourbaki, *Commutative Algebra*, Chapter VII (Divisors), §4 (reflexive modules over Krull domains), no. 2; a finitely generated projective module is reflexive. The formalization proves it (`PositivityTheory.HtPt.Gc.test_incl`).

## REQUESTS TO OTHER FILES

- P15_S9.tex, res:A.9.11: the proof of res:P9.S6.R11.L5 uses part (a) with κ = ζ_p − 1 (where v(κ)^{p−1} = v(p)) and κ = 4 for p = 2; the entry already covers this (no change needed, noted for the auditor).
- None otherwise.

## EDITORS' ITEMS

- The evidence file contains no lines addressed to the editors; no audit file names P9.S6.R09 or P9.S6.R11 with "proof repair"; the review's findings were all answered in REVIEW RESPONSES (no unrepaired blocker). Nothing applied or dismissed.
