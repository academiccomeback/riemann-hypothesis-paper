# Editorial pass ED7_a (2 Dec 2026): P7_S1, P7_S2, P7_S4_b, P7_S5_a to P7_S5_f, P7_S6_b

Files changed (each with an "EDITORIAL, 2 DEC 2026" section appended to its evidence file): `sections/P7_S2.tex`, `sections/P7_S4_b.tex`, `sections/P7_S5_a.tex`, `sections/P7_S5_d.tex`, `sections/P7_S5_e.tex`, `sections/P7_S5_f.tex`, `sections/P7_S6_b.tex`. Unchanged: `P7_S1`, `P7_S5_b`, `P7_S5_c`. Line ends were kept as CRLF.

All seven builds (`<key>_ed2`) are OK: 0 undefined control sequences and 0 multiply defined labels in each. The only undefined references point to labels in other files. Every newly added `\cref` target was found in a section file.

## APPENDIX A CITATIONS

### P7_S1
- List A is empty.

### P7_S2
- **res:A.8.14** (height of the formal group in characteristic p): **cited** in the proof of `res:P7.S2.R07`, at two places.
  - Part (a) replaces "(AEC, IV.1)". It gives the integer-polynomial coefficients of the formal group law and of [p] in a_4, a_6, and their reduction to Fbar_p.
  - Part (b) replaces "By AEC, IV.7". It gives [p] mod m = h(X^{p^H}) with h'(0) != 0 and H in {1,2}.
  - Check: the parameter is -x/y, as in the conventions before R05. The reduced equation has unit discriminant g_2^3 - 27 g_3^2, and the residue characteristic is p.

### P7_S4_b
- **res:A.3.16** (LP duality): **cited** at two places.
  - In the proof of `res:P7.S4.R09.L1` (a), as parts (c) and (b), replacing the Schrijver reference. The letter-degree programme is (P) with beta = D, gamma = 1 and s_2 = |O_n| >= 1 (n >= 2). It is feasible and bounded, so the dual is feasible and both optima are attained and equal.
  - In the proof of `res:P7.S4.R11.L7`, where the R09.L1 (a) argument is reused for every n >= 2.
- **res:A.8.15** (Gauss norm): **cited** at two places.
  - In Step 1 of the proof of `res:P7.S4.R09.L5`, with parts (a), (b) and (c) at the three facts used there. The Bosch–Güntzer–Remmert reference was dropped.
  - In the proof of `res:P7.S4.R09.L6`, at "with the Gauss norm".

### P7_S5_a
- **res:A.8.9** (Weierstrass functions): **cited** at all the named places of use in this file.
  - `res:P7.S5.R07.L4`:
    - In (c), part (d) for the addition formula.
    - In (g), part (f) for "elliptic without poles, so constant", and parts (a) and (c) for the expansion of wp and for wp'' = 6 wp^2 - g_2/2.
  - `res:P7.S5.R07.L16`:
    - Part (b) for quasi-periodicity and Legendre's relation. Here sg_Lambda = psi_L.
    - Part (d) for (T3). The entry requires u, v not in Lambda, so the sentence now applies the formula at u = z+P not in L and extends by continuity in z.
  - `res:P7.S5.R07.L18`: part (e). The sign and the product of the sigma(u_a - u_b) agree with the display.
  - `res:P7.S5.R08.L7`: part (d) for (A), and part (a) for sigma_L near 0.
  - Every Whittaker–Watson reference in the file is gone, so no "op. cit." is left dangling.
  - The use in `res:P6.S2.R06b.L1`/`L4` belongs to P6_S2 and is not in this job.
- **res:A.8.11** (Euler's addition theorem): **cited** in the proof of `res:P7.S5.R07.L19` (c)(i).
  - It is used in its formal-power-series form over the characteristic-0 field K, with (beta, kappa) = (3e_1, kappa). Here s in zK[[z]], s'(0) = 1 and s'^2 = 1 + 3e_1 s^2 + kappa s^4.
  - The sn/Whittaker–Watson reference and the "transferred as in R08.L7" clause were dropped, since the entry carries the formal form.

### P7_S5_b
- List A is empty.

### P7_S5_c
- List A is empty.

### P7_S5_d
- **res:A.4.21** (order of the inertia group): **cited** in the proof of `res:P7.S5.R13.L22`, replacing "Neukirch, I.§9".
  - E_0/K' is finite Galois, P | p, and p O_{E_0} is not contained in P^2. This is exactly the "in particular" clause of the entry.

### P7_S5_e
These four entries are all used in the proofs of `res:P7.S5.R19.L5` (i) and `res:P7.S5.R19.L6` (6).
- **res:A.10.9**: **cited**.
  - Part (a) at two places in L5 (i): the Q_p-embedding iota_E of K_G, and the extension to lambda: Qbar -> C_p. The Lang reference was dropped.
  - Part (b) in L6 (6), which is exactly its statement. The Lang references were dropped and the sketch kept.
- **res:A.4.14**: **cited**. Part (a) is cited beside A.10.9 (a) for iota_E. The last assertion of (c) is cited beside A.10.9 (b) in L6 (6).
- **res:A.10.10**: **cited** in L5 (i) as parts (a) and (c), replacing "Serre, Local Fields, II.4–5". A bounded homomorphism from W_{v'} lands in W(Fbar_p) and intertwines the two Frobenius maps. W_{v'} is a complete DVR with uniformiser p and residue field of p^{n'} elements. The entry's O_W is the paper's W(Fbar_p) in C_p.
- **res:A.8.17**: **cited** beside A.10.10 at the same place, as parts (a), (b) and (e). Here W(Fbar_p) is the closure of the integers of Q_p^unr.

### P7_S5_f
- **res:A.1.16** (Lagrange's four-square theorem): **cited** in Step 7 of the proof of `res:P7.S5.R20.L5`, applied to P_i P'_i >= 0. The Hardy–Wright reference was dropped.
- **res:A.4.40** (unimodular hermitian lattices): **cited** as parts (c) and (d) at two places.
  - Step 2 of the proof of `res:P7.S5.R20.L5`.
  - Step 2 of the proof of `res:P7.S5.R20.L10`.
  - Both places use local uniqueness: self-dual lattices in E^N are locally isometric to O_E^N. The unramified CM condition of `res:P3.S4.R01a` (b) is equivalent to E/E^+ being unramified at every finite place. The form is the standard one, and O_E^N is self-dual.

### P7_S6_b
- **res:A.8.18** (simplicity in the closed lowest alcove): **cited** in the (KerBar)/(KerP) item of the proof of `res:P7.S6.R12.L6`, replacing the Jantzen reference.
  - T = T_u is the level prime, and lambda_a - lambda_b + (b - a) <= T. The simplicity is used over a field of characteristic T.

Totals: 13 (file, entry) pairs cited, 0 not cited.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P7_S1 | P3_S4_a (pass 1) | R03 (8): M_G is defined before R13d.L1, not before R13a.L1 | already satisfied | P7_S7_h.tex now opens with "Notation for a local gain datum" (line 9, before `res:P7.S7.R13a.L1`). That paragraph defines O_G, the function module F_G, M_G and the edge operators. The pointer "before \cref{res:P7.S7.R13a.L1}" is therefore correct. P7_S7_i repeats a definition of M_G before R13d.L1. |
| P7_S1 | P3_S4_a (pass 2) | same | already satisfied | as above |
| P7_S1 | P3_S4_a (referee 2) | same | already satisfied | as above |
| P7_S2 | P6_S2 (pass 1) | ~line 338 relies on P6.S2.R08 (iii), whose proof is open | obsolete | The proof is now complete (pass-2 request). The paragraph does not call it open. |
| P7_S2 | P7_S5_f (pass 1) | merge (CD) if R10 states it as part (c) | already satisfied | The paragraph after the \Lean line of R10 says that (CD) is stated only in `res:P7.S5.R20.D1` (d) and is not an assertion of R10. |
| P7_S2 | P6_S2 (pass 2) | drop any wording that calls R08 (iii) open | already satisfied | No such wording. |
| P7_S2 | P7_S5_f (pass 2) | coordination notes unchanged | already satisfied | Informational only. |
| P7_S5_a | P7_S5_c (pass 1) | R08.L7, L8 are cited by R11.L9; no change | already satisfied | Informational only. |
| P7_S5_a | P7_S5_c (pass 2) | same, carried forward | already satisfied | Informational only. |
| P7_S5_b | P6_S2 (pass 1) | note (1) after R05 relies on P6.S2.R08 (iii), proof open | obsolete | The proof is now complete. Note (1) of `rem:P7S5R05-statement` cites (iii) without calling it open. |
| P7_S5_b | P6_S2 (pass 2) | drop wording that calls it open | already satisfied | No such wording. |
| P7_S5_c | P7_S2 (pass 1) | R11.P1 (b): cite R20.D1 (d), not the R10 ledger | already satisfied | (b) cites `res:P7.S5.R20.D1` (d). |
| P7_S5_c | P7_S5_d (pass 1) | write (Hyp) => (Hyp*) | already satisfied | It is `res:P7.S5.R11.L16`, with proof (lines 813–849). It is cited after (Ad) and in the theorem. |
| P7_S5_c | P7_S5_f (pass 1) | (Int) now defined in R20.D1 (a)–(c); R11.P1 (b) and R13 (CM-c) cite a nonexistent R10 (c) | already satisfied | R11.P1 (c) cites `res:P7.S5.R20.D1` (a)–(c), and (b) cites D1 (d). No ledger remains in the file. P7_S5_c does not prove (Int), so R20.L1 needs no new citation. |
| P7_S5_d | P6_S2 (pass 1) | R13.ledger: the inputs are no longer "deferred by the P6 ledgers" | already satisfied | The ledger now reads "two interface inputs of Part VII used in the deductions from" R07, R08. |
| P7_S5_d | P7_S2 (pass 1) | curve dictionary: cite R20.D1 (d) | already satisfied | (CM-c) of `res:P7.S5.R13`. |
| P7_S5_d | P7_S5_c (pass 1) | R13.L2: cite R11.LG as the open step | obsolete | R11.LG was resolved and removed (pass 2). |
| P7_S5_d | P7_S5_c (pass 2) | replace R11.LG by R11.L16 / R11.D1 | already satisfied | The proof of `res:P7.S5.R13.L2` cites R11.L16, R11.D1 (e) and R11.R1 (d). No R11.LG remains. |
| P7_S5_e | P7_S5_f (pass 1) | R19 (b) should name the bundle property | already satisfied | (b) states the property in quotation marks. |
| P7_S5_e | P7_S5_f (pass 2) | replace R20.L1.ledger citations by R20.L6, L5, L7–L10 | already satisfied | Step 2 of the proof of R19.L20 and R19.L11.ledger cite them. No R20.L1.ledger remains. |
| P7_S5_f | P7_S2 (pass 1) | write steps (i) and (iv) of ledger item (4) of R20.L1 | obsolete | The ledger was removed. (CD) is proved in `res:P7.S5.R20.L6`, whose Step 1 gives the algebraicity of s_2. |
| P7_S5_f | P7_S5_c (pass 1) | keep Steps 2, 5, 7 and (R3) of the proof of R20.L5 citable | already satisfied | They are unchanged. |
| P7_S5_f | P7_S5_e (pass 1) | R20.L2.ledger: say that R19 cites R20.L2 directly | obsolete | No ledger remark remains in P7_S5_f. |
| P7_S5_f | P6_S2 (pass 2) | R20.L7: cite P6.S2.R08.L7 (and L6), not R08.ledger (I) | applied | Proof of `res:P7.S5.R20.L7`, Part (ii). Checked: R08.L7 proves (Theta1) and (Theta2), i.e. theta_B^{(x)4} = kappa_B K_B, from the base data of R08.L6. |
| P7_S5_f | P7_S5_c (pass 2) | same as pass 1, carried forward | already satisfied | unchanged |
| P7_S5_f | P7_S5_e (pass 2) | same as pass 1; note that R19.L20 uses only R20.D1 | obsolete | as above |
| P7_S6_b | P7_S6_c (pass 1) | R12 ledger item (5): cite R15.L8 | already satisfied | The proof of R12 (c) applies `res:P7.S6.R15.L8`. The Ledger remark was removed. |
| P7_S6_b | P7_S6_c (pass 2) | same, carried forward | already satisfied | as above |

Totals: 28 requests. 1 applied, 27 already satisfied or obsolete, 0 need a writer, 0 not for this file.

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

- **Two pairs of entries in Appendix A overlap.**
  - `res:A.4.14` (a) and the last assertion of its (c) are the same as `res:A.10.9` (a) and (b).
  - `res:A.8.17` (a), (b), (e) duplicate `res:A.10.10` (a), (b), (c). The only difference is that A.8.17 (e) takes W(Fbar_p) to be the closure of the integers of Q_p^unr, while A.10.10 (c) takes O_W to be the closure of the ring generated by the prime-to-p roots of unity.
  - P7_S5_e now cites both members of each pair at the same places. If one member of a pair is retired, the second citation in R19.L5 (i) and L6 (6) should be dropped.
- **P7_S5_a, proof of R07.L4 (d).** It still cites Silverman, Prop. VI.3.6 for the uniformisation C/L -> E_L(C). `res:A.8.10` (a) states this, but A.8.10 was not in this file's list A, so it was not cited.
- **P7_S5_a, proof of R08.L7.** The Zariski-density sentence still cites Silverman VI.3.6 and VI.5.1. VI.5.1 is the uniformisation theorem, i.e. every (a, b) with a^3 != 27 b^2 is (g_2(L), g_3(L)). No Appendix A entry was checked for it.
- **P7_S2, proof of R10 (b), "The model and the isomorphism" (line 347).** The extension of lambda_0 to iota: C -> C_p by Steinitz could cite `res:A.10.9` (b) or the last assertion of `res:A.4.14` (c). Neither entry is in P7_S2's list A, so nothing was cited.
- **P7_S5_b.** `res:P7.S5.R05` (vii), extension of embeddings, is proved by `res:P7.S5.R05.L1`. A.10.9 (b) could be cited there, but it is not in that brief either.
- **P7_S5_a, line 301.** Legendre's relation is used in the derived form eta_L(omega) = s_2(L) omega + pi omega-bar / A(L), through the proof of R05.L5 (e). It was left pointing there and not at `res:A.8.9` (b), whose normalisation differs and needs that derivation.
