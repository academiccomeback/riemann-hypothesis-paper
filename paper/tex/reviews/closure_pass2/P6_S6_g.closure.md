# Closure report (second closing pass, 2 Dec 2026): P6_S6_g (units P6.S6.R43e, P6.S6.R43f, P6.S6.R43g, P6.S6.R44)

Build `P6_S6_g_close2`: OK, 40 pages (26 before this pass), 0 undefined control sequences, 0 multiply defined labels, max overfull 65pt (pre-existing). Every `\cref` target is in the file or in `label_index.tsv`. Ledger remarks: 2 before, 1 after. The first-pass report is in `reviews/closure_pass1/P6_S6_g.closure.md`; this report lists only what this pass did.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R43e.ledger | non-vanishing of the Bessel integral of the lowest K-type coefficient (`BesselNVGap`, cone of `besselNVG` 8,031 declarations), the only open input of res:P6.S6.R43e.L4(d) | (4) | written as a structured proof: eight new lemmas res:P6.S6.R43e.L8 to L15 in the Bessel setting of R43d (spherical function; convergence; transport NZ -> All; Gaussian base case far out on a ray; Capelli identities for Bessel functionals; unit steps by translation functors; interlacing walk; assembly with the identification of the lowest K-type coefficient); Step 5 of the proof of L4(d) now applies L15 and transports it to G_v; the remark keeps its label, retitled "Sources of the non-vanishing" (no longer a Ledger) |
| rem:P6.S6.R44.ledger | (a) bottom hypotheses and level hypothesis named, not defined | (5) | kept; cone sizes added (3,153 and 3,123 declarations) |
| rem:P6.S6.R44.ledger | (b) Steps 2-4 of the proof of R44 (shift and twist; conjugate vector, pairing form, anchor relation, bottom relation; coordinates) | (5) | kept; cone sizes added (3,388; 8,670; 3,149; 6,796; whole theorem 17,951) |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R43e.L8 -- added: properties of the spherical function Psi of the minimal K-type (equivariance, Psi(1)=1, smoothness, decay; decay of all right derivatives of its coefficients; realisation of Psi as the compression of a unitary representation to a K-type) (= `S7.psiAll`, `decDeriv`, `LemK.psiDatum`).
- res:P6.S6.R43e.L9 -- added: convergence of Bessel integrals over H_z x N_r and differentiation under them (= `NVHTop.intS`, `per_spec`, `TransportInt.intCoef_of`).
- res:P6.S6.R43e.L10 -- added: non-vanishing for one datum implies non-vanishing for every Cayley matrix, K-type model, Bessel datum of type u and every v != 0 (= `TransportInt.transport_of`).
- res:P6.S6.R43e.L11 -- added: non-vanishing for the parameters lambda_t, t large (= `Base.stepIBase`).
- res:P6.S6.R43e.L12 -- added: Capelli identities for Bessel functionals and Capelli projections onto eigenspaces (= `Capelli.capelliB`, `whittakerZeroStatement`, `capelliAPlus`, `capelliAMinus`).
- res:P6.S6.R43e.L13 -- added: unit steps lambda -> lambda +- e_s preserve non-vanishing when u_j != lambda_s +- 1/2 (= `Lap.step`).
- res:P6.S6.R43e.L14 -- added: walk from lambda_t to lambda(v,b) through Harish-Chandra parameters with gap >= h (= `Lap.walk`).
- res:P6.S6.R43e.L15 -- added: non-vanishing of the operator-valued Bessel integral of a lowest K-type coefficient of a gapped discrete series (= `Formalism.L2.SG.SplitPrimeNormLemmas.BesselNVGap`, model form).

No printed statement of an existing numbered result was changed. Text changed outside statements: Step 5 of the proof of res:P6.S6.R43e.L4(d); remark rem:P6.S6.R43e.ledger retitled and rewritten; size figures added in rem:P6.S6.R44.ledger.

## STILL OPEN

- rem:P6.S6.R44.ledger -- (a) the bottom hypotheses (`GlobalTheory.MiTop.BottomHypotheses`, cone 3,153: clauses (B1) `MiS.HypothesisAtPackage`, (B4) `RecTie.Used0`, (B5) `Core.Mi.IdE`, (B7) `PackageTie2.FinX` not defined in ordinary mathematics) and the level hypothesis (`GlobalTheory.MiS.LevelHypothesis`, cone 3,123); (b) Steps 2-4 of the proof of res:P6.S6.R44: `GlobalTheory.MiTop.exists_isShift_of_center_alt` (3,388), `GlobalTheory.Core.Mi.exists_conjVec`, `GlobalTheory.MiTop.PairingL2.pairForm_alt` (8,670), `GlobalTheory.T.conjugate_vector_central_twist_alt`, `GlobalTheory.MiTop.AtReal.anchor_word_alt` (3,149), the bottom relation `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` (6,796), the coordinate passage `Formalism.IndefR.Links.cj`, `colCrd_of_real_pack`. Whole theorem `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ`: 17,951 declarations. Depends on the definition of the real-package objects in P6_S6_e (whose own Ledger remarks remain).

## APPENDIX A REQUESTS

None new. (The classical inputs of the new lemmas are A.6.1(a),(b), A.6.7(a),(b), Weil/Fubini, Witt's theorem and Sylvester's law of inertia; the first-pass requests 1-4 stand.)

## REQUESTS TO OTHER FILES

- P14_S2_g, rem:P14.S2.R23.ledger: its open item ("the same open input recorded in rem:P6.S6.R43e.ledger") is now proved: res:P6.S6.R43e.L15 (model form), transported to the real place as in Step 5 of the proof of res:P6.S6.R43e.L4(d). The H_z x N_r operator-valued integral of L15 composed with the projection onto the pi-isotypic component gives the N-integral used there. Cite it and remove the Ledger remark (check that its hypotheses (Gap) imply (GB), as (GH) does here via `gapBig_of_gapHyp`).
- P16_S15 (table of open items, line with rem:P6.S6.R43e.ledger, "1,936"): remove that row; the remark is no longer a Ledger. rem:P6.S6.R44.ledger stays open.
- P15_S6, res:A.6.8(b): it restates res:P6.S6.R43e as a theorem of the literature; R43e is now proved in the paper without open items (P6_S6_g). A.6.8(b) should cite res:P6.S6.R43e (and res:P6.S6.R43e.L15 for the non-vanishing) instead of the literature.
- P6_S6_e, res:P6.S6.R42.L1 (h), (e) (repeated from the first pass, still needed for R44): define in ordinary mathematics the bottom hypotheses (B1)-(B7) and the level hypothesis, and the column forms and pairings at z t_S used by the bottom relation; then the bottom relation can become a numbered result and the hypotheses of res:P6.S6.R44 complete.

## EDITORS' ITEMS

- No new item addressed to the editors in the evidence file. The first-pass dispositions (conjugation convention: applied; place of the bottom relation: applied in part; letter a: dismissed; L4(e) for one fundamental domain: dismissed) stand unchanged.
- Audit flags (audit_FA6_04 and others): no unrepaired proof-repair flag for this file; audit_P14_b's open check (R44 prints its non-vanishing hypothesis in the M^ram form): verified, it does.
