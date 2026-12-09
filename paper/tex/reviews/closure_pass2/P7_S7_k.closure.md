# Closure report: P7_S7_k (units P7.S7.R41b, P7.S7.R41c)

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R41c.L3.ledger | the uniform estimate (E3): Sum over primes p <= X_bb of inert or signal class of log p (E_I(j,p) - (F^orb average)_+) <= C f b log X_bb (Lean `sz_eat_identity`, via `szEatI_of_stepA`, `stepA`, `prime_weighted_remainder_bound`, `sum_log_mul_max_zero_le_of_odd_addOrderOf`) | (4) | written: new lemmas res:P7.S7.R41c.L4 (primes of type Cs are +-1 modulo 2^{nu+2}; |A| <= o 2^nu) and res:P7.S7.R41c.L5 ((E3) with C_3 = 45 + 13|c_6| for x >= x_3(eps, K_dl1, K_dl2)); the (E3) paragraph of the proof of res:P7.S7.R41c.L3 now cites L5 (constants renamed C_3, x_3); remark retitled "On the estimate (E3)" (label kept) |

## CHANGED OR ADDED RESULTS

res:P7.S7.R41c.L4 added: primes of type Cs (for a prime of inert class whose Frobenius component has odd order: p = +-1 mod 2^{nu+2} and 2^{nu+2} <= p+1; moreover |A| <= o 2^nu); first root `UpperTheory.two_pow_dvd_sub_or_add_one_of_odd_addOrderOf_hP`, with the frame bound of `Formalism.HC.Frame.ord_le_o_mul_two_pow` added.
res:P7.S7.R41c.L5 added: the error sums at inert and signal primes ((E3) with explicit constant 45 + 13|c_6| at every point with size data satisfying the size conditions and x >= x_3(eps, K_dl1, K_dl2)); first root `sz_eat_identity`, in a stronger form (explicit constant, no parameter record or further constants needed).

## STILL OPEN

None.

## APPENDIX A REQUESTS

None (the prime sums use res:A.1.4 (d)).

## REQUESTS TO OTHER FILES

None.

## EDITORS' ITEMS

- Evidence, opening paragraph ("EDITORS: these recalls must be reconciled with the text of the chunk that writes P7.S7.R41a"): applied as a check, no change needed. The Conventions block cites res:P7.S7.R41a.D1 to D3; I_prod is D1 (l); the system numbers g_v, g_{0,v}, pi_v, de, lsz, cap, nu, dS are those of D1 (k) (the block says so, with the dictionary of names); (R1) is (A11), (R2) is clause (6), and (R3) with (LT1)-(LT4) is clause (11) (= L10 (b)) with the same hypotheses and bound.
- Review "Not repaired" ((E3) in the ledger): applied, resolved by L4, L5.
