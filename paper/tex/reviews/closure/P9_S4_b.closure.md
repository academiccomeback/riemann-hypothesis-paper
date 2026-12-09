# Closure report: P9_S4_b (fourth pass, 9 Dec 2026)

Closing editor, fourth pass. Ledger remarks before: 2 (`rem:P9.S4.R11.ledger`, `rem:P9.S4.R09.ledger`); after: 2 (`rem:P9.S4.R11.ledger` rewritten with narrower items; `rem:P9.S4.R09.ledger` unchanged). Four lemmas added (`res:P9.S4.R11.L19`--`L22`); no existing printed statement changed. Build `P9_S4_b_close4`: OK, 76 pages (67 before, +9), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 17 distinct undefined references, all in `label_index.tsv`. ASCII, CRLF preserved.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| rem:P9.S4.R11.ledger | (1) `GlobalTheory.T.exists_finite_theta_tuples_least_orders_unitary` (dom 62): polyhedral input `GlobalTheory.T.least_intCombination_minimiserCell_unitary` (dom 24) | (4) + (2) Steinitz | written: new `res:P9.S4.R11.L19` with full proof (cones covering a minimiser cell via Dickson's lemma and pigeonhole, phi as minimum of integral linear forms, polarisation identity for odd level, finiteness up to automorphisms, Steinitz) |
| rem:P9.S4.R11.ledger | (1) same entry point: assembly of the tuples (`GlobalTheory.UPoinc.exists_uLocTuples_theta`) | (4) | written in the proof of `res:P9.S4.R11.L5` |
| rem:P9.S4.R11.ledger | (1) same entry point: trait-order comparison at a point `GlobalTheory.T.unitaryComparison_lattice_periods_at_point` (dom 36, resting on `GlobalTheory.T.exists_minimal_psiCoordinate_associated_fourierPower`, dom 71, shared with the Siegel case) | (5) | kept as the narrowed Ledger item (1); stated as input (a) in the proof of `R11.L5` |
| rem:P9.S4.R11.ledger | (1) `GlobalTheory.T.exists_unitaryApproxPoincareSeries` (dom 279) | (5) | kept |
| rem:P9.S4.R11.ledger | (1) `GlobalTheory.UPoinc.DescentPow.exists_idealSheaf_comap_uValThru` (16 beyond 279) | (5) | proof read, not written (needs the approximate Poincare series and the p-adic classical-point infrastructure); kept |
| rem:P9.S4.R11.ledger | (2) `GlobalTheory.GSep.exists_vPre_traitsOn_chart` (dom 320) | (5) | not attempted; kept |
| rem:P9.S4.R11.ledger | (3) `GlobalTheory.T.lowerDatumObject_comes_from_base_of_linearPoints` (dom 107) | (4) + (2) moduli existence, Serre tensor construction | written in full: new `res:P9.S4.R11.L20` (unit-period pre-degeneration data over a local base: balancing by the dual-basis argument, symmetrising with varpi_0, quadratic refinement psi), `res:P9.S4.R11.L21` (local ring of linear points on the lower moduli), `res:P9.S4.R11.L22` (lower moduli objects with linear points come from lower moduli bases); proof of `R11.L7`(ii) rewritten to cite `L22`; removed from the remark |
| rem:P9.S4.R11.ledger | (3) `GlobalTheory.LowDat.exists_lower` (dom 305) | (5) | kept as the narrowed Ledger item (3) |
| rem:P9.S4.R09.ledger | (1) `GlobalTheory.T.exists_fourierTermSystem_regular_traits_given_chart` (dom 354) | (5) | not attempted; kept |
| rem:P9.S4.R09.ledger | (2) `GlobalTheory.T.torsion_theta_values_abelianPart_defined_over` (dom 172) | (5) | proof surveyed (finite-orbit argument; core `GlobalTheory.T.conjugate_torsion_point_polarised_fibre_image`, dom 162), not written; kept |

## CHANGED OR ADDED RESULTS

- `res:P9.S4.R11.L19` -- added -- least integer combinations on minimiser cells (first Lean root `GlobalTheory.T.least_intCombination_minimiserCell_unitary`).
- `res:P9.S4.R11.L20` -- added -- unit-period pre-degeneration data with prescribed periods over a local base (first Lean root `GlobalTheory.T.exists_generating_degenerationData_principalTriple`).
- `res:P9.S4.R11.L21` -- added -- the local ring of linear points on the lower moduli (first Lean root `GlobalTheory.T.exists_localRing_linearHomScheme_lowerObject`).
- `res:P9.S4.R11.L22` -- added -- lower moduli objects with linear points come from lower moduli bases (first Lean root `GlobalTheory.T.lowerDatumObject_comes_from_base_of_linearPoints`).
- (Proofs only, statements unchanged: `res:P9.S4.R11.L5` (assembly of the theta tuples), `res:P9.S4.R11.L7` (part (ii)). Unnumbered definition paragraph before `res:P9.S4.R11.L13`: level of the lower moduli object corrected, see EDITORS' ITEMS.)

## STILL OPEN

- `rem:P9.S4.R11.ledger` (1): in `res:P9.S4.R11.L5`, the trait-order comparison of theta-coefficient ratios at a point (`GlobalTheory.T.unitaryComparison_lattice_periods_at_point`, about 36 dominated, resting on `GlobalTheory.T.exists_minimal_psiCoordinate_associated_fourierPower`, about 71, shared with the Siegel case); the approximate Poincare series (`GlobalTheory.T.exists_unitaryApproxPoincareSeries`, about 279); the Cartier ideal descent (`GlobalTheory.UPoinc.DescentPow.exists_idealSheaf_comap_uValThru`, about 16 beyond).
- `rem:P9.S4.R11.ledger` (2): in `res:P9.S4.R11.L6`, the unitary Fourier pre-system (`GlobalTheory.GSep.exists_vPre_traitsOn_chart`, about 320).
- `rem:P9.S4.R11.ledger` (3): in `res:P9.S4.R11.L7`, descent of the abelian part to a lower unitary moduli object (`GlobalTheory.LowDat.exists_lower`, about 305).
- `rem:P9.S4.R09.ledger` (1)--(2): in `res:P9.S4.R09.L4`, the normal W_8-theta Fourier system with traits (`GlobalTheory.T.exists_fourierTermSystem_regular_traits_given_chart`, about 354) and torsion theta descent (`GlobalTheory.T.torsion_theta_values_abelianPart_defined_over`, about 172).

## INHERITED

- None.

## APPENDIX A REQUESTS

1. *Representability of unitary PEL moduli problems.* Let E be a CM field with a unitary host (d_E, sqrt(-d_E), varpi_0, complex conjugation, rho_0), (Lambda, <.,.>, p_1, p_2) a unitary PEL datum with p_1 + p_2 >= 1, and l = (M, Mfrak, A) a unitary level datum (M >= 3 odd, Mfrak Mfrak-bar = (M), Mfrak + Mfrak-bar = O_E, A >= 1). Then a unitary moduli scheme X_0/K_A exists in the sense of the conventions of `P9_S4_b`: a smooth quasi-projective K_A-scheme of relative dimension d_H = (1/2)[E:Q] p_1 p_2 carrying a universal principally polarised unitary abelian scheme with O_E-action, Mfrak-level structure and A-torsion level map (compatible with the Tate pairing and the Lie signature condition), representing the moduli problem on reduced K_A-schemes and rigid on dual numbers. References: R. Kottwitz, *Points on some Shimura varieties over finite fields*, J. Amer. Math. Soc. 5 (1992), section 5; K.-W. Lan, *Arithmetic compactifications of PEL-type Shimura varieties* (2013), Chapter 1. (Used in the proof of `res:P9.S4.R11.L21`; formalized as `GlobalTheory.Moduli.moduli_scheme_exists`.)
2. *Steinitz finiteness.* For a number field E and q in N there are finitely many isomorphism classes of finitely generated projective O_E-modules of rank at most q (every such module of rank r >= 1 is isomorphic to O_E^{r-1} + a for a fractional ideal a, whose class determines it; the ideal class group is finite). Reference: J. Milnor, *Introduction to Algebraic K-Theory*, Chapter 1. (Used in Step 6 of the proof of `res:P9.S4.R11.L19`; formalized as `GlobalTheory.ProjModFinIso.finitely_many_iso_classes`.)
3. *Serre's tensor construction.* Let S be a scheme, B/S an abelian scheme of relative dimension g with an action of a commutative domain O that is finite over Z, and X a finitely generated projective O-module. Then the functor T -> Hom_O(X, B(T)) on S-schemes is represented by an abelian scheme X^dual (x)_O B over S of relative dimension rk_O(X) g, with a universal O-linear point. Reference: B. Conrad, *Gross-Zagier revisited*, in Heegner Points and Rankin L-Series, MSRI Publ. 49 (2004), the section on Serre's tensor construction. (Used in the proof of `res:P9.S4.R11.L21`; formalized as `GlobalTheory.HomScheme.exists_homObj_relDim`.)

## REQUESTS TO OTHER FILES

- None. (`rem:P9.S4.R11.ledger` keeps its label; its only external citation, the table in `P16_S13_b.tex`, says "Ledger noted", which remains true.)

## EDITORS' ITEMS

- Definition paragraph before `res:P9.S4.R11.L13` (lower unitary moduli base): it said the lower moduli object has "level l"; the Lean (`GlobalTheory.UCanon.LowObj` is `Obj D' (LowDat.lowLevel l) ...`, and `GlobalTheory.LowDat.lowLevel l` replaces A by M') gives level l_low = (M, Mfrak, M') over K_{M'}; repaired, and the new lemmas use l_low.
