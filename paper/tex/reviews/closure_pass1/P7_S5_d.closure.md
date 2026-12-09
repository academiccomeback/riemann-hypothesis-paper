# Closure report: P7_S5_d (unit P7.S5.R13, kernel conditions for the true columns)

Ledger remarks: 7 before, 5 after (each remaining one rewritten to say exactly what is open). Build `P7_S5_d_close`: OK, 19 pages
(15 before), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; undefined references only to labels of
other files. Details per item, with the Lean read: evidence file, section CLOSURE.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R13.L2.ledger | (Hyp) implies (Hyp*) (Lean `reading_is_kernel`) | (1) | Proof of L2 cites res:P7.S5.R11.L8 and the implication recorded in res:P7.S5.R11 (after (Ad)) and res:P7.S5.R11.R1 (d); its justification belongs to P7_S5_c (request below). Remark removed. |
| res:P7.S5.R13.L2.ledger | smoothness and algebraicity of the translates | (1) | Already derived in res:P7.S5.R11.L8 from res:P6.S2.R03 and (Alg); kept as a sentence. |
| res:P7.S5.R13.L3.ledger | partner identity \|lambda_{tau*}(conj y)\| = \|lambda_tau(y)\| at p = d | (4) | Written in the proof of L3 (sigma_g from res:P3.S4.R02 (P1), (-1,1,0)(-1,-1,0) = iota_d, inertia at d, same prime gives same absolute value). Remark removed. |
| res:P7.S5.R13.L3.ledger | iota_d lies in the inertia group at d (Lean `jnt_inertiaD`) | (1) | res:P2.S1.R06 (v). |
| res:P7.S5.R13.L3.ledger | identification of the partner coordinate | (3) | Checked: partner defined by group elements; Lean `inertia_d` = ((1,-1),1) = iota_d confirms the coordinate order. Dismissed as a gap. |
| res:P7.S5.R13.L5.ledger | (i) unitary matrix for h_p = 0 | (4) | Written in the proof of L5 (a) from Steps 1-4, 6 of res:P7.S5.R11.L4 with z.1 = z. |
| res:P7.S5.R13.L5.ledger | n_p = 1 when h_p = 0 | (3) | By definition (ord(0) = 1), inline. |
| res:P7.S5.R13.L5.ledger | (ii) unitary substitution preserves integral host logarithm | (5) | Kept, stated precisely. |
| res:P7.S5.R13.L5.ledger | (iii) one letter: theta expansion at real places | (5) | Kept, stated precisely. |
| res:P7.S5.R13.L5.ledger | (iv) unit quotients for odd n_p | (5) | Kept. |
| res:P7.S5.R13.L5.ledger | (v) orbit coordinates for odd n_p | (5) | Kept. |
| res:P7.S5.R13.L5.ledger | (vi) odd period gives the theta product form | (5) | Kept. |
| res:P7.S5.R13.L7.ledger | (i) integral jets of p-combinations away from d | (5) | Kept; ledger now gives the chain read at top level and the three inputs not reconstructed. |
| res:P7.S5.R13.L7.ledger | (ii) change of bases for integral jets | (4) | New Lemma res:P7.S5.R13.L13; Step 3 of L7 cites it. |
| res:P7.S5.R13.L7.ledger | Steps 1 and 4, naming of the kernel-form tie | (3) | Already complete in the text; pointers kept for identification. |
| res:P7.S5.R13.L8.ledger | (i) local shape theorem at d | (5) | Kept; chain and inputs stated. |
| res:P7.S5.R13.L8.ledger | (ii) \|lambda(c_D(tau))\| = 1 at d | (4) | New Lemma res:P7.S5.R13.L12 (all primes l not dividing Q_S, l != q); L8 cites it. |
| res:P7.S5.R13.L9.ledger | L9: (Hyp) from the column side | (5) | Kept, entry points and sizes. |
| res:P7.S5.R13.L9.ledger | L10: duties of the standard kernel | (5) | Kept. |
| res:P7.S5.R13.L9.ledger | L11: unit pair scalars | (5) | Kept; the two projections "not located" are now named. |
| res:P7.S5.R13.L9.ledger | records (H0), (H2), (H4), (H5), (H7) not unfolded | (5) | Kept; now cites the component descriptions in res:P14.S2.R30ab, res:P14.S2.R31b. |
| res:P7.S5.R13.ledger | (i) (K2): images of rational value vectors of constructed entry data | (5) | Kept. |
| res:P7.S5.R13.ledger | (ii) (K3): hypotheses of res:P6.S2.R07 (ii) | (5) | Kept. |
| res:P7.S5.R13.ledger | (iii) (K4): trivial stage-0 stabilisers of the twisted chains | (1) | res:P7.S5.R19.L3; (K4) paragraph of the theorem's proof rewritten. |
| res:P7.S5.R13.ledger | note on the parameters upsilon^0, beta^0 | (3) | Not a gap; moved to Remark res:P7.S5.R13.rem. |

## CHANGED OR ADDED RESULTS

res:P7.S5.R13.L12 — added: generators of an arithmetic realisation are units at every prime l not dividing Q_S with l != q (in particular at d).
res:P7.S5.R13.L13 — added: change of bases (adapted matrices, generator scaling) preserves integral jets along Y(L,L'), giving Hurwitz integrality.

(No printed statement of an existing numbered result was changed. Proofs changed: L2, L3, L5 (a), L7 Steps 2-3, L8, theorem (K4).
Non-numbered text added: the paragraph "Generators and integral jets" before L12, which recalls (O6) of res:P6.S2.R02 and defines
"integral jets along Y(L,L')"; Remark res:P7.S5.R13.rem extended by the parameter note.)

## STILL OPEN

- res:P7.S5.R13.L5.ledger — the curve-data / host-logarithm calculus for n_p = 1 and odd n_p: unitary substitution (Lean `GlobalTheory.T.subst_unitary_logarithmic_coordinates`, resting on `Formalism.L2.Th1.C.unitary_inverse_identity` and `Formalism.L2.Th1.Top.CalcC_proof`), one-letter shape (`GlobalTheory.T.exponentShape_of_integralClass_oneLetter`, 18 decl), unit quotients (`UpperTheory.exists_unit_quotient_of_normOne_unramified_ultrametric`, 47), odd orbit coordinates (`UpperTheory.stdSeries_orbit_coordinate_change_of_odd_inert`, 52), odd period (`UpperTheory.integral_mvExp_sum_logS_of_odd_period`, 13); entry points `GlobalTheory.KerStd.thetaExpansionRealPlaces_stdSer_of_adm` (44), `UpperTheory.lattice_pairs_odd_degree_isometric` (117).
- res:P7.S5.R13.L7.ledger — integral jets of p-combinations away from d: `GlobalTheory.T.integralJets_normalisedThetaCombinations_away_d` (29); inputs `GlobalTheory.T.normalisedThetaFamily_normalised_all_places` (64), the integral models at p >= 5, 2, 3 (about 25), `GlobalTheory.ThLoc.jetsIntegral_three` (38 lines).
- res:P7.S5.R13.L8.ledger — local shape theorem at d: `GlobalTheory.T.shape_normalisedThetaCombinations_dualBases_at_d` (79); inputs `normalisedThetaFamily_normalised_all_places` (64), `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime` (62), `GlobalTheory.GoodModelFive.goodModel_five`.
- res:P7.S5.R13.L9.ledger — record-level facts of L9, L10, L11: `GlobalTheory.kerEntTied_hyp` (46), `GlobalTheory.Pdv.duty_of_std` (57), `GlobalTheory.Pdv.unUnit_stdKer` (44), and the unfolding of (H0), (H2), (H4), (H5), (H7).
- res:P7.S5.R13.ledger — (K2) `GlobalTheory.PdvKm.vqTie_kerEntC` (75 lines, definitional: constructed entry data); (K3) `GlobalTheory.KFiClose.kFi_of_tie` (335; kernel law `GlobalTheory.T.classSum_term_law_stabiliser_target`, 243).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P7_S5_c.tex (res:P7.S5.R11, sentence after (Ad); res:P7.S5.R11.LG item (v)): please write the implication (Hyp) => (Hyp*); res:P7.S5.R13.L2 now relies on it through res:P7.S5.R11.L8. The Lean proof (`Formalism.L2.Ker.reading_is_kernel`, 14 lines, with `theta_coset_kernel`, `twist_lattice_kernel`, `kernel_comparison_holds`, `IntOff.*`, `half_periods_torsion`, `snum_relIdx`; all PROOF-READ by this editor) is elementary: the kernel of a reading is the push-forward of a twisted-lattice theta function, which the Heisenberg relations expand as a finite sum over pairs (x,y) of coset representatives of translates U_{x+y}e with coefficients alpha_Q(x) hat(Phi_x)(y) alpha_Q(y) exp(-pi i E(x,y)); these are algebraic and integral outside S(u,mu) (values of exp(pi i r) with r rational of denominator dividing the level c, the inverse of a relative index whose prime factors divide c, and the reading coefficients), and the translation vectors are killed by c modulo the lattice. About one page.
- P6_S2.tex (res:P6.S2.R08.ledger, item (2)): the injections of the stage-0 stabilisers of the twisted chains at the constructed points are now proved in res:P7.S5.R19.L3; cite it there. Items (1) of res:P6.S2.R08.ledger and res:P6.S2.R07.ledger (the Part VII inputs to (K2), (K3)) remain open in res:P7.S5.R13.ledger items (i), (ii); cite res:P7.S5.R13 (the consumer) rather than "Part VII".

## EDITORS' ITEMS

- "Note for the editors: the split contains one DEFINITION (res:P7.S5.R13.D1)": dismissed (labelling/blueprint matter; the printed text is correct).
- REVIEW RESPONSES M3 ("unfolding (H0), (H2), (H4), (H5), (H7) needs the Part XIV records before Part VII; editors' decision"): dismissed for this pass. Part XIV now exists, but res:P14.S2.R30ab and res:P14.S2.R31b also describe the column inputs by components without unfolding them; the definitional gap is recorded in res:P7.S5.R13.L9.ledger.
- REVIEW RESPONSES m9 ("INFERRED: the first coordinate of sgm is epsilon_q"): applied — verified (Lean `inertia_d` = ((1,-1),1) = iota_d of res:P2.S1.R06 (v)); the proof of L3 now works with the group elements directly and no longer mentions epsilon_q.
- Evidence "Routes" (L3 common denominators INFERRED): no longer relevant to this file (that step is in res:P7.S5.R11.L3).
