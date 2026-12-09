# Closure report: P8_S4_c (closing editor, Pass 2, job P8_S2_a+2)

Ledger remarks before: 1 (6 items). After: 0 (resolved all 6 items). Build `P8_S4_c_g` (post-referee): OK (`pages=35`, up from `29`, +6 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 4 undefined references only to other files (`res:P8.S4.R12`, `res:P2.S4.R01b`, `res:P8.S4.R16.L4`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S4.R21.ledger | (1) normal form of actual transfer matrix (`P.normal_form_actual`) | (4) | Added `res:P8.S4.R21.L21` (`\Origin{F}`, spectral decomposition of $\mathcal G^{-1}\mathbf Q^X_{22}$ via $\U(\mathsf k)\downarrow\U(\mathsf k-1)$ branching and Lagrange interpolation, extending via `actual_start`, `zeta_commutes` and `theorem_S_ring`). Updated `L8` Step~1 to cite `L21`. |
| res:P8.S4.R21.ledger | (2) pointwise action of $\mathcal G^{-1}\mathbb T_{22}$ and self-adjointness of $\mathcal C$ (`P5.Kfp.diagonal_transfer_action`, `qdet_symm`) | (4) | Added `res:P8.S4.R21.L20` (`\Origin{F}`, Gram signature $(1,1)$ orthogonal complement, skew-adjointness of $d\pi'$, `star_quantum_minor`, basis change contraction in `capelli_two_by_two` and `right_type_action`). Updated `L7` to cite `L20`(ii). |
| res:P8.S4.R21.ledger | (3) formal adjointness of Capelli-type operators (`P5.HerA.pairAt_t_adj_cpt'`) | (4) | Added `res:P8.S4.R21.L23` (`\Origin{F}`, reduction to compactly supported scalar functions, unimodular integration by parts on $G_{\mathsf r}$ giving `elementary_generator_adjoint`, and Capelli minor involution identity `HermAlg`). Updated `L10` to cite `L23`. |
| res:P8.S4.R21.ledger | (4) existence of level transport (`P.level_transport_hermitian`) | (4) | Added `res:P8.S4.R21.L24` (`\Origin{F}`, induction on rank, Jacquet scaling via uniqueness of Haar measure on $H_z,H_{z'},\mathcal N$, coordinate-freezing intertwining, and `slice_family_good`). Updated `L14` to cite `L24`. |
| res:P8.S4.R21.ledger | (5) analytic core: step derivative expansion (`CutSE.expansion_l2_of_open_estimates`) & level-0 $L^2$ (`HerD.hermitian_level_zero_positive_rank`) | (4) | Added `res:P8.S4.R21.L25` (`\Origin{F}`, level-0 square integrability on $K_0$ via Bessel differential operators `rma_main` and wave-transfer commutation) and `res:P8.S4.R21.L26` (`\Origin{F}`, mirroring $\widetilde{\mathbb B}_0(\mathbf w)$, one-letter integration by parts, $(1+\abs y^2)^2$ weighting, and spectral Fourier decay `radDecay_of_spec`). Updated `L15` and `L16`(b) to cite `L26` and `L25`. |
| res:P8.S4.R21.ledger | (6) domination of the Bessel integrand on $\Omega^+$ (`P.bessel_integral_domain`) | (4) | Added `res:P8.S4.R21.L22` (`\Origin{F}`, LU-orbit gauge bounds $g_{\mathcal N}(n),g_{\mathcal N}(n')\le C_4 X^{3\mathsf r}$, $\operatorname{Ad}$-conjugation bound $(\Lambda_1 X^{6\mathsf r})^{m_0}$, admissible decay $X^{-A_0}$ and integrability of $g_{\mathcal N}^{-\beta}$). Updated `L9`(ii) to cite `L22`. |

## CHANGED OR ADDED RESULTS

- Added `res:P8.S4.R21.L20` (`\Origin{F}`, lemma: Pointwise action of $\mathbb T^X_{22}$ and self-adjointness of $\mathcal C$).
- Added `res:P8.S4.R21.L21` (`\Origin{F}`, lemma: Spectral decomposition of $\mathcal G^{-1}\mathbf Q^X_{22}$).
- Added `res:P8.S4.R21.L22` (`\Origin{F}`, lemma: Domination of the Bessel integrand on $\Omega^+$).
- Added `res:P8.S4.R21.L23` (`\Origin{F}`, lemma: Formal adjointness of the Capelli-type operators).
- Added `res:P8.S4.R21.L24` (`\Origin{F}`, lemma: Existence of level transport and Jacquet scaling).
- Added `res:P8.S4.R21.L25` (`\Origin{F}`, lemma: Level-0 square integrability for positive rank).
- Added `res:P8.S4.R21.L26` (`\Origin{F}`, lemma: Square-integrable derivative expansion of $\mathcal P^{\mathbf w}_0$).
- Proofs updated (statements unchanged): `res:P8.S4.R21.L7`, `res:P8.S4.R21.L8` (Step~1), `res:P8.S4.R21.L9` (ii), `res:P8.S4.R21.L10`, `res:P8.S4.R21.L14`, `res:P8.S4.R21.L15`, `res:P8.S4.R21.L16` (b).
- Removed `res:P8.S4.R21.ledger` completely.

## STILL OPEN

None.

## APPENDIX A REQUESTS

None. (Carried forward from Pass 1: none. Classical input cited in L19: Molev, *Yangians and classical Lie algebras*, AMS 2007, Chapter 1; plus standard finite-dimensional unitary branching $\U(\mathsf k)\downarrow\U(\mathsf k-1)$, Gram--Schmidt, unimodularity of $\U(\mathsf k,1)$, Fourier inversion, Cauchy--Schwarz, Fubini--Tonelli, Lagrange interpolation.)

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R21.L20` through `res:P8.S4.R21.L26` (all `P8_S4_c`, lemma), remove `res:P8.S4.R21.ledger` (and carry forward Pass 1 request to add `res:P8.S4.R21.L19`).

## EDITORS' ITEMS

None.
