# Closure report: P6_S6_f (Part VI, Section 6, chunk 6; units P6.S6.R42a to P6.S6.R43d)

Ledger remarks before: 2 (rem:P6.S6.R42a.L1.ledger, rem:P6.S6.R42a.ledger). After: 1 (rem:P6.S6.R42a.ledger, rewritten). Build: OK, 27 pages (20 before), 0 undefined control sequences, every \cref target exists in the file or in label_index.tsv.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R42a.L1.ledger | (a) support of the function of level type: Phi(x), Phi(g.x) non-zero, g in Off(s) => g_f in K_s | 4 | new lemma res:P6.S6.R42a.L9 (proof follows `GlobalTheory.SuppLevO.finE_mem_lev`) |
| rem:P6.S6.R42a.L1.ledger | (b) separation by finite Heisenberg operators (the two relations) | 4 | new lemma res:P6.S6.R42a.L10 (finite Fourier analysis on Lambda_e/Nk Lambda_e, duality of the two halves; follows `GlobalTheory.HalfSep.sep`) |
| rem:P6.S6.R42a.L1.ledger | (c) finite Heisenberg combinations commute with the Fock construction | 3 | one sentence + `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors` in the proof of L1 |
| rem:P6.S6.R42a.L1.ledger | (c) theta-function laws (Heisenberg operators preserve theta functions; pairing integrable; adjointness) | 3 | method stated + `GlobalTheory.HeisThetaLaws.heis_theta_laws`, `GlobalTheory.ThetaPairingLaws.ipO_laws` in the proof of L1 |
| rem:P6.S6.R42a.L1.ledger | (z) archimedean zeta non-vanishing (assembly from the lift and zeta laws of P6.S3.R03) | 4 | new lemma res:P6.S6.R42a.L14 (follows `GlobalTheory.RealZetaProof.realZeta`) |
| rem:P6.S6.R42a.L1.ledger | (z) factorisation of Fock coefficients over the real places | 4 | new lemma res:P6.S6.R42a.L12 (induction over sets of places, follows `GlobalTheory.FockProdCoef.ipTh_ptOf_glue`), resting on the one-place identity res:P6.S6.R42a.L11 |
| rem:P6.S6.R42a.L1.ledger | (z) one-place identity: matrix coefficient over a vacuum is <x,x> times a constant independent of x | 5 | new lemma res:P6.S6.R42a.L11 with Step 2 (polarisation) written; Step 1 still open, kept in rem:P6.S6.R42a.ledger |
| rem:P6.S6.R42a.L1.ledger | (z) Haar decomposition of Haar measures on G_{s,inf} | 3 | sentence + `GlobalTheory.T.integral_realUnitary_haar_eq_prod_Upq_haar` in L14 |
| rem:P6.S6.R42a.L1.ledger | (z) bound of the Weil coefficient by a power of the doubling height | 4 | new lemma res:P6.S6.R42a.L13 (doubling see-saw, Siegel-Weil section in the degenerate principal series, Iwasawa; follows `GlobalTheory.TwBound.tw_bound`; cites P4.S3.R13.L6, P4.S3.R13.L7, P4.S4.R03 (b), A.5.12 (b)(ii), A.5.1) |
| rem:P6.S6.R42a.ledger | (d) Cartan frame, adapted majorant, conjugate values in the cusp forms of P4.S4.R03 | 3 | sentence + `GlobalTheory.T.thetaChainStage_realData_conj_value_mem_cuspForms` in the proof of L5 |
| rem:P6.S6.R42a.ledger | (e) places of F above 2 split in E (and Witt index < t) | 1 | \cref{res:P4.S4.R00b} (ii) (and (i)); host of the point contains a raw host (P3.S4.R02 (P1), P2.S5.R05 (a), P1.S5.R09) |
| rem:P6.S6.R42a.ledger | (f) Fock test functions fixed by the lattice Heisenberg operators off S | 3 | method stated (disjoint supports) + `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS` in L5 |
| rem:P6.S6.R42a.ledger | (f) chi_{S,j+1}, chi_{T,j+1} unramified off S | 1 | (C3), (C5) of \cref{res:P6.S3.R01} |
| rem:P6.S6.R42a.ledger | (g) doubling height continuous, in (0,1], product formula on Off(s) | 1 | \cref{res:P4.S4.R03} (b) |
| rem:P6.S6.R42a.ledger | (g) partial normalising factor analytic, non-zero on Re s > 0 | 1 | \cref{res:P4.S4.R03} (b) |
| rem:P6.S6.R42a.ledger | (g) quotient integral equals the integral over the fundamental domain | 3 | sentence + `GlobalTheory.T.integral_quotient_eq_setIntegral_fundamentalDomain` in L5 |

Counts: kind 1: 4; kind 2: 0; kind 3: 6; kind 4: 5; kind 5: 1 (16 items).

## CHANGED OR ADDED RESULTS

- res:P6.S6.R42a.L9 added: support of a function of level type (stronger form than the Lean root: any Phi with the support property of h_fin).
- res:P6.S6.R42a.L10 added: separation by finite Heisenberg operators (two relations for theta = T(Phi)).
- res:P6.S6.R42a.L1 changed: the assumption of the ledger facts (a)-(c) removed.
- res:P6.S6.R42a.L11 added: Fock coefficients at one real place over different vacua (proof incomplete at Step 1, Ledger).
- res:P6.S6.R42a.L12 added: factorisation of Fock coefficients over the real places.
- res:P6.S6.R42a.L13 added: Fock coefficients bounded by the doubling height to the power rk Y'/2.
- res:P6.S6.R42a.L14 added: archimedean zeta integrals of a step (Lean RealZeta), under the node gap and A.6.2.
- res:P6.S6.R42a.L4 changed: hypotheses now the node gap and A.6.2 (ledger facts removed).
- res:P6.S6.R42a.L5 changed: hypotheses now the node gap and A.5.1, A.5.2, A.5.3, A.5.4, A.5.5, A.5.8, A.6.2, A.6.3 (ledger facts removed).
- res:P6.S6.R42a.L7 changed: printed text unchanged, but it inherits the new hypotheses of L5.
- res:P6.S6.R42a changed: hypotheses now the node gap, admissible c and A.5.1, A.5.2, A.5.3, A.5.4, A.5.5, A.5.8, A.5.10, A.6.1, A.6.2, A.6.3 (ledger facts removed).
- res:P6.S6.R43a changed: clause (C12), the measure normalisations, printed as in `MeasG.IsTextNorm`, `MeasW.IsTextNorm` (referee finding F16).

## STILL OPEN

- rem:P6.S6.R42a.ledger; Step 1 of the proof of res:P6.S6.R42a.L11: for fixed tau, b in U(Y)_tau and polynomials P, Q, the quotient <omega(b^(tau),1) pt_tau(x;P), pt_tau(x;Q)>_X / <x,x>_X is the same for all non-zero theta functions x that are Fock vacua at tau (uniqueness of the Fock model at one real place, with the scalar fixed by the exponent of the character). L12, L14, L4, L5, L7 and the theorem P6.S6.R42a depend on it. Lean entry points: `GlobalTheory.VacCoefAtPlace.coef_vac` (68 lines), with `GlobalTheory.OnePlaceFock.fock_at_one_place` (38 lines), `GlobalTheory.ArchRec.LieAtPlace.lieAt_of_vacAt` (dominated subtree 19), `GlobalTheory.ArchRec.SideAt.side_at`, `GlobalTheory.ThetaL2InnerProduct.exists_l2_unitary_theta_of_fundamentalDomain`, `GlobalTheory.ArchRec.FockCoef.coef_of_side` (191 lines), `GlobalTheory.nonempty_fockData_pair` (dominated subtree 210). Size: transitive cone of `GlobalTheory.T.fockCoefficient_realPlace_two_vacua` about 5.4e3 declarations (mostly shared Fock and Weil definitions).

## APPENDIX A REQUESTS

None. (Classical facts used: A.5.1, A.5.12 (b)(ii), A.6.2, and the Iwasawa decomposition of the doubled group, which the text cites as proved in the formalization, `GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice`; Part IV uses the same decomposition, P4.S4.R03 and its Ledger.)

## REQUESTS TO OTHER FILES

- P6_S3, res:P6.S3.R05: the statement is printed for stages for (c,w) only; it is used here (L4, L7, via (N12)) for stages for c. Add "(or for c)" to the hypotheses, as in res:P6.S3.R04; the printed proof applies verbatim (the only twisted-specific step, |chi_{s'}| = 1, is P6.S3.R02 (a) for stages for c). Lean: `GlobalTheory.T.thetaLiftUpwards_in_cuspSpan`, `GlobalTheory.T.thetaLiftUpwardsAdjoint_of_rapidDecay`, `GlobalTheory.T.thetaLiftChain_fockVector_levelLaws`. (Referee finding F9.)
- P6_S5_a, res:P6.S5.R05.L1: the inputs (F) and (B) of its proof are delegated there as routine verifications. (F) rests on the one-place identity, now res:P6.S6.R42a.L11, which carries a real argument and is still open, and on the induction of res:P6.S6.R42a.L12. (B) is proved in the formalization by the doubling route of res:P6.S6.R42a.L13, not by "a direct estimate of the Gaussian integral". L11 to L13 are stated for arbitrary hermitian spaces, models, Weil data and vacuum vectors, so they can be cited there.
- P6_S3, res:P6.S3.R04.ledger (iii): the untwisted analogue of the spherical property off S is handled here by a two-sentence argument (disjoint supports; `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS`). The twisted version there may be closable the same way (`GlobalTheory.T.twistedChainStep_fockVectors_spherical_offS`). This is a suggestion only.

## EDITORS' ITEMS

- Evidence F2 ("add the Consequence clause to P6.S3.R03 or keep the ledger item"): applied differently. The consequence is now proved in this file as res:P6.S6.R42a.L14, with L11 to L13. Nothing is needed in P6.S3.R03.
- Evidence F9 (P6.S3.R05 printed only for twisted stages): applied in this file through (N12), checked against the printed proof of P6.S3.R05. The request to P6_S3 is filed above.
- Evidence F10 (check P4.S4.R03 against HeckeForm): applied. P4.S4.R03 is now printed. Its (c) has the form used in L5 (partial L-value, d^S, doubling height, the Petersson coefficient of conj F, up of conj F). Its (b) gives the height facts and is cited.
- Review F16 (R43a (C12) NOT CHECKED): applied. (C12) is now printed from `MeasG.IsTextNorm` and `MeasW.IsTextNorm`.
- Evidence R43c "RefCheck pending (Knapp)": applied. The unverified secondary reference "(ref to verify)" was removed; the primary citations A.6.7 and A.6.1 stay.
- Evidence R43d "Jiang-Sun-Zhu, Theorem A (ref to verify)": applied. The text now cites A.6.4 with the article title and no theorem number; the Appendix entry carries the reference.
- Evidence R43d "reference for the local Sobolev bound to be added by editors": dismissed. This is a standard local Sobolev embedding on a coordinate neighbourhood, and the printed text says so.
- Evidence R43a "editors may wish to rename a, f_a": dismissed. The letters are defined locally, and P6_S6_g cites them.
