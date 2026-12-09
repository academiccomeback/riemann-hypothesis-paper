# Closure report: P3_S4_a (closing editor, job P3_S4_a+2, 2026-11-30)

Ledger remarks before: 1. After: 1 (`res:P3.S4.R01e.ledger`, reduced to four records of (X6)). Build `P3_S4_a_close`: OK, 29 pages, 0 undefined control sequences, 0 multiply defined labels; every `\cref` target is in this file or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P3.S4.R01e.ledger | (X5) ring record, period data of finite extensions, construction of B_cris, B_dR, θ, logarithms (tie record) | (1) | (X5) now "a period system for l" with citation of `res:P0.S1.R09.D2` (1)-(4); wrong pointers "Part X, section 1" removed |
| res:P3.S4.R01e.ledger | (X6) local Hecke datum | (1) | cited `res:P11.S1.R01` (H1)-(H14) |
| res:P3.S4.R01e.ledger | (X6) twisting record, exponent record | (1) | cited `res:P11.S4.R10.L1` (a)-(e) |
| res:P3.S4.R01e.ledger | (X6) type record and its two compatibilities; automorphic record (parts used); identities for Z_i, Z^good_i; fourth tie | (1) | cited `res:P11.S5.R07.D1` (b), (c); the two compatibilities stated from the Lean (`IdempotentMatchesAction`, `nStage_trivialCharacter_coeff_eq`); "parity" corrected to the parameter tie (Par) |
| res:P3.S4.R01e.ledger | (X6) local bridges | (1) | cited `res:P0.S1.R09.D3` (1) (admissible period datum without its period system) |
| res:P3.S4.R01e.ledger | (X6) automorphic record beyond its recalled parts, base-change record, theta record over (twisting, exponent), local / base-change / residual ties, type-record maps bc, rbar | (5) | kept; Ledger remark rewritten to exactly these, with entry points and sizes |
| res:P3.S4.R01e.ledger | (X9) module of invariant lattice functions, rank d | (1) | cited the module M_G of Part VII (paragraph before `res:P7.S7.R13d.L1`; `res:P7.S1.R03` (8)); finrank convention stated |

## CHANGED OR ADDED RESULTS

res:P3.S4.R01e -- changed: (X5) is a period system for l (res:P0.S1.R09.D2); (X6) cites the definitions of the local Hecke datum and its records, states the two compatibilities of the type record, names the parameter tie (Par) instead of "parity"; (X9) cites M_G and states the rank convention (0 if infinite).

## STILL OPEN

- res:P3.S4.R01e.ledger; the four records of (X6) not unfolded anywhere in the paper: the automorphic record beyond the parts recalled in res:P11.S5.R07.D1 (c) and in the proof of res:P11.S1.R12.L1; the base-change record; the theta record over the twisting and exponent records; the local, base-change and residual ties (with the type-record components bc, rbar). Lean entry points: `Formalism.BasicNotions.NAut` (DataN.lean 510-714, about 205 lines of fields), `Formalism.BasicNotions.NBC` (30 lines), `Formalism.BasicNotions.NTh` (79 lines), `Formalism.MainNotions.N.LocTie`, `N.BcTie`, `N.RbarTie` (53 lines), `NTypes.bc`, `NTypes.rbar`; reached from the D7 fields `naut`, `nbc`, `nth`, `loc_tie`, `bc_tie`, `rbar_tie`. These are definitions (about 370 Lean lines), not arguments; no result of Part III uses them.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P7_S1.tex, `res:P7.S1.R03` (8): it says that M_G and the edge operators are defined "before res:P7.S7.R13a.L1"; the definition of M_G is the paragraph "Local gain data and their lattices" of P7_S7_i.tex, before `res:P7.S7.R13d.L1`.
- P16 (Appendix D tables and the ledger statistics of P16_S15.tex, "Part 3 (5 remarks ...)"): Part III now has 2 Ledger remarks (`res:P3.S4.R01e.ledger`, `res:P3.S4.R08a.ledger`); the rows for `res:P3.S4.R09a.ledger`, `rem:P3.S4.R22c.ledger`, `rem:P3.S4.R19.ledger` should be removed and the two remaining rows reduced to the residues now stated.

## EDITORS' ITEMS

- Notation proposals (W6) of the evidence file (letters of words, members (C, 𝖠, Π), 𝖻𝖾(ρ), T°, ...): dismissed; blueprint-level, the printed text is consistent with them.
