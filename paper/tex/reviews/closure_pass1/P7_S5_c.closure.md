# Closure report: P7_S5_c (unit P7.S5.R11, kernel entries at inert places)

Ledger remarks: 1 before (`res:P7.S5.R11.LG`, seven items), 1 after (rewritten; one item). Build `P7_S5_c_close`: OK, 23 pages (17
before), 0 undefined control sequences, 0 multiply defined labels; 4 overfull boxes > 10pt, all pre-existing (Lean lines of L2, L4, the
theorem; statement of L5); undefined references only to labels of other files, all present in the label index. Details per item, with the
Lean read: evidence file, section CLOSURE.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R11.LG | (i) first-level relations of the curve: (F1) for beta_0 = cob_F(phi) | (4) | New lemma res:P7.S5.R11.L9: the cube relation on the formal group of the short curve is cited from res:P7.S5.R08.L7, res:P7.S5.R08.L8 (written meanwhile in P7_S5_a); the transport to the Lubin-Tate law (homomorphism theta = t(upsilon L(x)), comparison phi ~ phi_W o theta, splitting of the coboundary) is written out following `first_level_curve_holds` / `transport_first_level_holds`. Proof of L5 cites L9. |
| res:P7.S5.R11.LG | (i) (F2) for beta_0 (adjointness for sigma^2-fixed integral scalars, from the norm relation on units) | (4) | New lemma res:P7.S5.R11.L10 (norm relation and adjointness for all alpha with abs(alpha) <= 1, sigma^2 alpha = alpha; Z_p-linearity; (F2)), following `BrC.all`, `norm_adjoint_all_places`, `norm_for_all_alpha`, `adjoint_from_norm_form`, `adjoint_additive_alt`, `two_units`. Proof of L5 cites L10. |
| res:P7.S5.R11.LG | (ii) level-one biextension hypotheses of the torus average | (4) | New lemma res:P7.S5.R11.L11 (torus invariance, no low bidegree, coboundary integrality in orbit-logarithm coordinates), following `biextension_hypotheses_of_conditions`; uses res:P7.S4.R02.L1, L2, L3 (Step 3). (B1)-(B4) paragraph of the proof of L5 rewritten to cite it. |
| res:P7.S5.R11.LG | (iii) Gauss model theorem | (4) | New lemmas res:P7.S5.R11.L12 (hyperbolic sums; the argument of `hyperbolic_plane_split`) and res:P7.S5.R11.L13 (Gauss model; `HypShape_of`, `CalcC_proof`). Step 1 of the proof of L6 cites L13. |
| res:P7.S5.R11.LG | (iv) averaging theorem (`Formalism.L2.Th1.D.b0`) | (4) | New lemma res:P7.S5.R11.L14, proved from res:P7.S4.R02.L1 (c), (d) and res:P7.S4.R02.L3 (the averaging identity already in the paper) plus an integral substitution; Step 3 of the proof of L6 cites L14. |
| res:P7.S5.R11.LG | (v) kernel identity: (Hyp) implies (Hyp*) | (5) | Kept as the only item of the rewritten remark, with what is missing and the Lean entry points and sizes. The theorem, L8 and their proofs are under (Hyp*) and complete. |
| res:P7.S5.R11.LG | (vi) existence of orthonormal p-local bases; translation of the series of (Int) into host-logarithm form | (1) | Existence: new short lemma res:P7.S5.R11.L15 assembling Steps 2, 5, 7 and fact (R3) of the proof of res:P7.S5.R20.L5 with a unitary transport. Translation: (D5) of (CD), res:P7.S5.R20.D1 (d), cited in the proof of P1. |
| res:P7.S5.R11.LG | (vii) the inert integrality statement (Int) itself | (1) | (Int) is stated precisely in res:P7.S5.R20.D1 (c) and derived in res:P7.S5.R20.L1 (5) through res:P7.S5.R20.L5 (inputs (I-a)-(I-d) recorded in res:P7.S5.R20.L1.ledger). Here (Int) is a hypothesis of P1; P1 and R1 (a) now cite these results. |

## CHANGED OR ADDED RESULTS

res:P7.S5.R11.L9 — added: first-level relations (F1) of beta_0 = cob_F(phi) for the data of curve data other than the Frobenius lift (Lean `first_level_curve_holds`, specialised to breve Q_p).
res:P7.S5.R11.L10 — added: for phi with (F1) and the norm relation on units, the norm relation and adjointness for every alpha in O_sigma = {abs(alpha) <= 1, sigma^2 alpha = alpha}, Z_p-linearity, hence (F2) (Lean `BrC.all`, `second_level_of_norm_holds`).
res:P7.S5.R11.L11 — added: torus invariance, absence of low bidegree, coboundary integrality in orbit-logarithm coordinates for the torus average built from (U), (L), (F1), (OW), (RU) (Lean `biextension_hypotheses_of_level_one`).
res:P7.S5.R11.L12 — added: hyperbolic sum identity sum_i phi(E(sum_e f L(t_e) + f' L(t'_e))) ~ sum_e beta_0(t_e, t'_e) for a hyperbolic pair with values in O_sigma (Lean `hyperbolic_sum_identity`).
res:P7.S5.R11.L13 — added: Gauss model Theta'(h) = exp(-Phi) U_0 with Phi ~ sum_e beta_0(X_0e, X_1e) (Lean `HypShape_of`; printed for an arbitrary finite index set H, the Lean for H = {1..nu} x {1..N0} x {1..N1}).
res:P7.S5.R11.L14 — added: averaging in orbit coordinates (Lean `Formalism.L2.Th1.D.b0`, statement `B0`, with the field map taken to be breve Q_p in C_p).
res:P7.S5.R11.L15 — added: existence of an orthonormal p-local basis of Y(L,L') for admitted (L,L') at p >= 5 with (-d/p) = -1 (Lean `orthBasisExists_of`).
res:P7.S5.R11.P1 — changed: hypotheses (a), (b), (c) now name the printed statements res:P7.S5.R20.L1 (3) (lattice form), (CD) of res:P7.S5.R20.D1 (d) and (Int) of res:P7.S5.R20.D1 (c), instead of "described here, not defined" and a reference to a ledger remark of P7.S2 that no longer exists; (b) now describes the dictionary by its clause (D5) (an integral model C' for which integrality of the series of (c) gives an integral host logarithm) instead of "an identity"; (c) adds "that is, log-integral in the sense of res:P7.S5.R20.D1 (b)". Content unchanged (Lean `hostAt_inert` with `GenusOneModelExistsLattice`, `CurveDict`, `IntInert`).
res:P7.S5.R11 — changed (parenthetical only): "by a theorem of the formalization not reproduced here (Ledger, item (v))" becomes "not proved in this paper (res:P7.S5.R11.LG)"; hypotheses and conclusion unchanged.
res:P7.S5.R11.R1 — remark (no statement): (a) now says that the three statements of P1 are derived in res:P7.S5.R20.L1 (3)-(5), the proofs of (4), (5) there resting on the inputs of res:P7.S5.R20.L1.ledger; (d) reference to the Ledger updated.
res:P7.S5.R11.LG — remark rewritten: only the open implication (Hyp) => (Hyp*).

(Proofs changed: L5 (paragraphs (F1),(F2) and (B1)-(B4)), L6 (Steps 1 and 3), L8 (reference), P1. Non-numbered text added: paragraph
"Formal points" before L9.)

## STILL OPEN

- res:P7.S5.R11.LG — the implication "(Hyp) of res:P7.S5.R11.R1 (d) implies (Hyp*)". Missing: definitions in the paper of the reading of a kernel of an arithmetic realisation (set of primes of O_E, level, lattices, coefficient function), its ambient datum and seam, the lattices LamC, AC, BC whose relative indices occur, the twisted-lattice theta function (Lean `xiV`/`thC`), and the Heisenberg expansion that writes the pushed theta function as a finite sum of translates with coefficients integral outside S(u,mu) and translation vectors of order supported in S(u,mu). Lean entry points: `Formalism.L2.Ker.reading_is_kernel` (14 lines; dependency cone 629 declarations), `Formalism.L2.Ker.theta_coset_kernel` (cone 100), `Formalism.L2.Ker.twist_lattice_kernel` (cone 41), `Formalism.L2.Ker.half_periods_torsion` (cone 31), `Formalism.L2.Ker.kernel_comparison_holds` (cone 389). Consumers: res:P7.S5.R13.L2 and res:P7.S5.R13 (through res:P7.S5.R13.L9), which use (Hyp).

## APPENDIX A REQUESTS

None. (The classical input of item (i), the sigma addition formula, now enters only through res:P7.S5.R08.L7, which cites Whittaker and Watson, A Course of Modern Analysis, §20.53, and gives the transfer to formal series.)

## REQUESTS TO OTHER FILES

- P7_S5_d (res:P7.S5.R13.L2, and the use of (Hyp) in res:P7.S5.R13 through res:P7.S5.R13.L9): the requested implication (Hyp) => (Hyp*) was not written in this pass (budget; it needs definitions of the reading objects first). res:P7.S5.R13.L2 should cite res:P7.S5.R11.LG as the open step rather than "the implication recorded in res:P7.S5.R11 (after (Ad)) and res:P7.S5.R11.R1 (d)".
- P7_S5_f (res:P7.S5.R20.L1 (5) and res:P7.S5.R20.L1.ledger): nothing on (Int) or (I-a)-(I-d) is proved here; no change needed. Note that res:P7.S5.R11.L15 cites Steps 2, 5, 7 and fact (R3) of the proof of res:P7.S5.R20.L5 (which use none of (I-a)-(I-d)); if that proof is restructured, those steps should stay citable (ideally as numbered lemmas).
- P7_S5_a (res:P7.S5.R08.L7, L8): cited by res:P7.S5.R11.L9 for the cube relation of the short Weierstrass curve over C_p; no change requested.

## EDITORS' ITEMS

- Evidence line 25 ("these lemmas are NOT in the results files; the order check should be re-run; L3, L8, L5 (bHyps), ... are shared with later users"): dismissed for the printed text (blueprint/results-file matter); the later users cite these labels.
- Referee finding 5 (P1 (b), (c) not defined; reference to a non-existent part of res:P7.S2.R10): applied — P1 now cites the printed (CD) and (Int) of res:P7.S5.R20.D1 (also requested by the closing editor of P7_S5_f).
- Referee finding 4 (definition of (Hyp)): not applied; it is the remaining Ledger item.
