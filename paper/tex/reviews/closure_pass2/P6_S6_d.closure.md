# Closure report: P6_S6_d (units P6.S6.R27, R28, R29, R30, R32)

Ledger remarks before: 3 (`res:P6.S6.R32.L2a`, `res:P6.S6.R32.L3a`, `res:P6.S6.R32.L5`). After: 0 (labels kept; L2a, L3a retitled
"Formal sources of ...", L5 "Dependencies of R32"). Build: `build_section.py ... --name P6_S6_d_close`: OK, 33 pages (was 23),
0 undefined control sequences, 0 multiply defined labels; every \cref resolves in the file or in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R32.L2a | (F3) compact open level group `FirstCells.exists_level` | 3 | one sentence in (F3) of the proof of R32.L2, pointer |
| res:P6.S6.R32.L2a | non-vanishing of the BF flattening is invariant under R_J (`flatMap_handedFunction_vanishing_period_invariant`) | 4 | new fact (F4) in the proof of R32.L2: equivariance of the BF flattening (proved for R18) plus injectivity; Cells step cites (F4) |
| res:P6.S6.R32.L3a | (1) C is a real bi-vacuum kernel, ctr is bi-theta (`seeSaw_commonRealDatum_biTheta_vacuum_contraction`) | 4 | new Lemma R32.L6 (with definition of bi-theta kernel); R32.L1 vacuum definition corrected to the Lean `IsLatVac` |
| res:P6.S6.R32.L3a | (2) collapse of the finite-adelic integral to Q (`seeSawDoubleStep_finiteIntegral_collapse_twistPlaces`, dom 68) | 4 | new Lemmas R32.L7 (factor lemma), R32.L8 (hand-over invariance under R_J, R_B), R32.L9 (eight invariance/support properties), R32.L10 (collapse); cited in R32.L3 (ii) |
| res:P6.S6.R32.L3a | (3) change of base points (`seeSaw_iteratedIntegrand_vacuumForm_base_points`) | 3 | identity written out in R32.L3 (ii), pointer |
| res:P6.S6.R32.L3a | (4) unfolded kernel data = c_G c_T two_j (`seeSaw_unfoldedData_eq_kernelData_at_level`) | 3 | chain (PL5), (F2), (PL7), (PL1) written out in R32.L3 (ii), pointer |
| res:P6.S6.R32.L3a | (5) flattening maps independent of the step (`theta_flatMap_indep_unfoldingStep`) | 3 | one sentence in R32.L3 (i), pointer (`FlatIndep.flat_indep`, `ValFin.ctr_indep`) |
| res:P6.S6.R32.L5 (and inline ledger in proof of R32.L4) | last-step period as integral over F_Upsilon (`lastTwoSteps_doubleLiftPeriod_eq_integral`) | 4 | new Lemma R32.L11 (translations, R23, level-0 transport + last volume tie, R22, Weil bi-action); cited in R32.L4 |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R32.L1 — changed: definition of "vacuum at P" now H(2u)f=f on the lattice group Λ_P(N,N') and H(u)f=f on its elements in the image of an idempotent (Lean `Vac`/`IsLatVac`/`latO`), instead of invariance under the whole lattice.
- res:P6.S6.R32.L6 — added: ctr (resp. lst) of vacua is a bi-theta kernel and op_j of it a real bi-vacuum kernel (`seeSaw_commonRealDatum_biTheta_vacuum_contraction`); defines "bi-theta kernel".
- res:P6.S6.R32.L7 — added: quotient integral over a product G_1G_2 from one over G_1, factor μ(K_1K_2)/ρ(R∩K_1K_2) (`integral_quotient_eq_integral_factor_quotient`).
- res:P6.S6.R32.L8 — added: hand-over function invariant under R_J in h_1, Bessel period invariant under R_{B'} in h_2 (`doubleStepIntegrandBesselPeriodInvariant_proof` = `HandInv`).
- res:P6.S6.R32.L9 — added: invariances (i)-(iii), (v)-(vii) and supports (iv), (viii) of the twisted double-step integrand (eight `T.doubleStep...` lemmas).
- res:P6.S6.R32.L10 — added: collapse, finite-adelic iterated quotient integral = ϖ_j(σ) times the Q-integral (`seeSawDoubleStep_finiteIntegral_collapse_twistPlaces`).
- res:P6.S6.R32.L11 — added: Bessel period of the double lift = integral over F_Upsilon of the double definite lift along lst (`lastTwoSteps_doubleLiftPeriod_eq_integral`), and continuity/automorphy of the double lift.

(Proofs changed, statements unchanged: R32.L2, R32.L3, R32.L4, R32. Remarks retitled/rewritten: R32.L2a, R32.L3a, R32.L5, R32.rem.)

## STILL OPEN

None in this file. Dependency recorded (not a ledger of this file): step (5) of the proof of res:P6.S6.R32.L11 uses the
commutation of the Weil bi-action (`GlobalTheory.T.seeSawWeilBiAction_commutes`, `GlobalTheory.SeeSaw.BiAct`; prover
`GlobalTheory.SeeSaw.biAct_all`, dominated subtree about 24), which is law (i) of res:P6.S6.R26.ledger (file P6_S6_c), open there
at the time of this pass. It is cited there, not delegated.

## APPENDIX A REQUESTS

None (classical facts used: uniqueness of Haar measure, Fubini/Tonelli, unimodularity of direct factors; all standard and used as
in R28.L1).

## REQUESTS TO OTHER FILES

- P6_S6_c, res:P6.S6.R18.L1 (present in the file, not yet in the label index): when indexed, the citations "equivariance law of the
  BF flattening ... proof of \cref{res:P6.S6.R18} (Step 1)" in (F4) of R32.L2 and (E1) of R32.L8 can point to it directly.
- P6_S6_c, res:P6.S6.R19.ledger item (1) (equivariance of the FB flattening under R_B): the computation is sketched in (E3) of the
  proof of res:P6.S6.R32.L8 (following `flatFB_flagN` and `jacobiToBesselFlat_intertwines_weilAction`); the R19 editor may use it.
- P6_S6_c, res:P6.S6.R26.ledger law (i) (BiAct): res:P6.S6.R32.L11 depends on it; when it is resolved, nothing changes here.
- P6_S6_c, res:P6.S6.R25: the twist index set is written 𝒯 there (clash with the top set of C.2); this file uses 𝔖 and says so.

## EDITORS' ITEMS

- Conventions paragraph "notation of R25 (not yet written)" (evidence only): dismissed, R25 exists and is cited.
- R27.L2 archive route: dismissed (difference recorded in res:P6.S6.R32.rem).
- R28.L3 "editors may wish to check": dismissed (proof present, referee repair m3).
- (PL2) "expand if required": already applied (referee M1).
- 𝔖 versus 𝒯: dismissed here; request to P6_S6_c above.
- `liftSum` (R26 roots): dismissed, concerns P6_S6_c only.
- R16 does not state step independence (review, not repaired): applied, now a routine sentence with pointer in R32.L3 (i).
