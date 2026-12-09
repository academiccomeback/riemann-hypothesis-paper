# Closure report: P8_S2_a (units P8.S2.R01, P8.S2.R04, P8.S2.R05)

Ledger remarks before: 2 (10 items). After: 1 (rem:P8.S2.R05.ledger, one item: the normal position of relevant degenerate pairs).
Build: `P8_S2_a_close`, OK, 27 pages (21 before), 0 undefined control sequences, 0 multiply defined labels; all undefined references are labels of other files present in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S2.R04.ledger | (1) neatness of K_u relative to Gamma(u) | (1) | cited res:P14.S2.R23.L5 in L3, L3(ii), L4(iii) (hypothesis (K) is part of the level conditions); its Step 2 is ledgered in P14_S2_g: argument forwarded below |
| rem:P8.S2.R04.ledger | (2) rational Levi decomposition S^rat(u) = N(u)(F) Gamma(u); level decomposition | (4); (1) | new res:P8.S2.R04.L7 (proof written: Levi component = p_u o gamma on W_u); level decomposition = Step 1 of res:P6.S6.R43f.L2 (cited) |
| rem:P8.S2.R04.ledger | (3) counting statement in L6(ii) | (4) | new res:P8.S2.R04.L8: (a) Levi finiteness (definite W, lattice L_W), (b) fibre counting with constant C_cnt; L6(ii) cites L8(b) |
| rem:P8.S2.R04.ledger | (4) admissibility witness; norm congruence | (4) | new res:P8.S2.R04.L9 (frame congruences (a), (b)); L4(ii), L6(iii) cite it |
| rem:P8.S2.R04.ledger | (5) level fact P6.S6.R43f.L1(5) | (1) | cited res:P6.S6.R43f.L1 (5) (already in the proof of L1); its proof belongs to P6_S6_g |
| rem:P8.S2.R05.ledger | (1) realisation statement (GeomB) for relevant terms with G = 0 | (4) + (5) | new res:P8.S2.R05.L4 (a) (stronger form, for every h in H_t) proved from the normal position (NP1)-(NP3); the normal position itself remains open (rewritten Ledger) |
| rem:P8.S2.R05.ledger | (2) decomposition h = kappa n | (4) + (5) | new res:P8.S2.R05.L4 (b) proved from the normal position; same remaining input |
| rem:P8.S2.R05.ledger | (3) cocompactness of RO(t) in R | (2) | cited (arithmetic subgroups of unipotent groups are cocompact; Raghunathan Ch. II) with a pointer to the formal proof `rational_cocompact_holds`; Appendix A request below |
| rem:P8.S2.R05.ledger | (4) identity terms meeting columns (diagonal and off diagonal) | (4) | new res:P8.S2.R05.L3 (a)-(d) (volume identity by the homomorphism argument); off-diagonal realisation = identity case of R05.L4(a) |
| rem:P8.S2.R05.ledger | (5) constancy of G, relevance (and genericity) on flag classes | (4) | new res:P8.S2.R05.L2 (G, relevance, congruence to F_u; identity type implies congruence); genericity constancy is not used in this file |

## CHANGED OR ADDED RESULTS

- res:P8.S2.R04.L7 (added): rational Levi decomposition of S^rat(u), with the Levi component named.
- res:P8.S2.R04.L8 (added): (a) Levi finiteness for S^rat(u') between row lattices; (b) the counting bound used in L6(ii).
- res:P8.S2.R04.L9 (added): frame congruences: kappa in K_2 gives an admissibility witness; a witness gives the flag congruence of kappa.
- res:P8.S2.R05.L2 (added): G, relevance and congruence to F_u are invariants of flag classes; identity type implies congruence.
- res:P8.S2.R05.L3 (added): identity terms: congruence, diagonal description, volume identity, conjugation of S(u), N(u) and characters.
- res:P8.S2.R05.L4 (added): realisation (stronger form of GeomB) and decomposition (FixedDecompositionZero) for pairs in normal position.

No existing printed statement was changed.

## STILL OPEN

- rem:P8.S2.R05.ledger; the normal position (NP1)-(NP3) of (F_u, F'_t) for a relevant term t with G(t) = 0 (the subspace identities of the normal form of a pair of flags), used only in res:P8.S2.R05 (c) through res:P8.S2.R05.L4; Lean entry points `PI.SchurPlaces.nfRat` (statement `PI.SchurPlaces.NFRat`), `Formalism.HermitianLatticeCounting.Final.S6.normalForm` = `Formalism.HermitianLatticeCounting.P.existsNormalForm` (statement `Formalism.HermitianLatticeCounting.S6.NormalForm`, `NFFull`); size: dominated subtree 35 declarations, file `Formalism/FlagUnipotentLattices/MinkowskiFactorialBounds/ExistsHasLeadingCoeffOfMemSpanBelow.lean` of 1713 lines. The same normal form is item (6) of rem:P8.S6.R05.ledger.

## APPENDIX A REQUESTS

Proposed entry (to sit near A.4.4 or A.6.3):
**Arithmetic subgroups of unipotent groups are cocompact.** Let F be a number field, U a unipotent linear algebraic group over F (a Zariski-closed subgroup of GL_N defined over F all of whose elements are unipotent), and Gamma a subgroup of U(F) commensurable with the stabiliser in U(F) of an O_F-lattice of F^N (for instance that stabiliser itself). Then Gamma is a discrete subgroup of U(F tensor_Q R) and U(F tensor_Q R)/Gamma is compact; in particular a measurable strict fundamental set of Gamma in U(F tensor_Q R) has finite positive Haar measure. Reference: M. S. Raghunathan, *Discrete Subgroups of Lie Groups*, Springer 1972, Chapter II (lattices in nilpotent Lie groups; the integral points of a unipotent Q-group form a cocompact lattice), applied to the restriction of scalars Res_{F/Q} U; A. Borel, *Introduction aux groupes arithmetiques*, Hermann 1969. Used in res:P8.S2.R05 (a), (b) (the groups RO(t) in R and NO(u) in N(u)_infinity). The formalization proves the case used directly (`Formalism.L2.SG.TermOp.Vanish.rational_cocompact_holds`, `Formalism.L2.SG.Closed.VolPosC_holds`).

## REQUESTS TO OTHER FILES

- P14_S2_g.tex, res:P14.S2.R23.L5, Step 2 (rem:P14.S2.R23.ledger item (2)); used here by citation. The Lean argument (read for this closure): with kappa = (h x_u)^{-1} gamma_f (h x_u) in K_2, the definition of K_2 makes kappa unipotent modulo g on the sublattice of L_f orthogonal modulo g to e^0_a, f^0_a, z^0 (`GU.coreOfProj`: (kappa - 1)^k maps it into g L_f); hence gamma restricted to W = {e_a, f_a, z_u}^perp preserves the lattice Lambda(h) cap W and (gamma - 1)^k maps it into g times it (`GU.globStep_holds`, key step `hkey`); an automorphism of finite order of a lattice that is unipotent modulo a proper ideal containing a rational prime p has p-power order (`Col.UnipMod.exists_pow_eq_one`: (1+N)^{p^b} is congruent to 1, and a finite-order element of the principal congruence group of order prime to p is trivial); applying this at a prime over g_0 and at one over g_1 (g_0 different from g_1) gives gamma|_W = 1 (`LemmaN.lemmaNcGlob_of_exists`), and gamma fixes U pointwise, so gamma = 1.
- P6_S6_g.tex, rem:P6.S6.R43f.ledger item (2): the rational Levi decomposition `Formalism.L2.SG.Pf.Level.ratLevi_holds` used for res:P6.S6.R43f.L4 (a) is now res:P8.S2.R04.L7 (forward reference possible).
- P8_S6_a.tex, rem:P8.S6.R05.ledger item (6): the normal form of relevant degenerate pairs is also the remaining item of rem:P8.S2.R05.ledger; whichever file writes it should be cited by the other. Steps (1) and (5) of P8.S6.R05.L1 (b) concern flags congruent to F_u; res:P8.S2.R05.L2 (c) may help.
- P8_S6_d.tex (closure request recorded there): Step 1 of res:P8.S6.R12 may now cite res:P14.S2.R23.L5 directly, as the proof of res:P8.S2.R04.L3 (ii) does.

## EDITORS' ITEMS

- P8_S5_h closure request (neatness: cite res:P14.S2.R23.L5 with hypothesis (K) = level conditions): APPLIED.
- P8_S6_d closure request (direct reference for the neatness of K_u): APPLIED in this file (L3 cites res:P14.S2.R23.L5); no separate numbered neatness result is added here, as P14.S2.R23.L5 is that result.
- P8_S5_c closure request (add the pair conditions (P1)-(P3) of the formalization to (O4)): DISMISSED; they are defined in res:P8.S5.R06.L12 where they are used, and (O4) needs only s_0 and the scalar relation; adding them here would duplicate a definition.
- P8_S2_a evidence: no line addressed to the editors besides the Ledger items (all treated above).
- Flagged proofs (audits): no "proof repair" entry for P8.S2.R01, R04, R05; the referee's unrepaired findings were the Ledger items treated above.
