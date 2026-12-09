# Closure report: P7_S6_c (unit P7.S6.R15)

File: `paper/tex/sections/P7_S6_c.tex`. Build `--name P7_S6_c_close`: OK, 20 pages (was 16), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 105 undefined references point to labels of other files listed in `label_index.tsv`. Ledger remarks: 1 before (11 items), 1 after (5 items).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S6.R15.Ledger | (1) standard tied symmetric column forms (`colsTiedSym_std`, dom 417) | (5) still open | kept as new item (1), with the used properties (a) period tie, (b) shape of the level characters, (c) lower-map tie stated precisely |
| res:P7.S6.R15.Ledger | (2) standard symmetric twisted columns at primes (`colsTwPTiedS_std`, dom 281) | (5) still open | kept as new item (2) |
| res:P7.S6.R15.Ledger | (3) lower-map tie and branching-norm identity | (5) for the lower-map tie; (3) for the branching-norm identity | branching-norm identity defined and proved by one sentence with pointer (`beOnTie_true`) in the proof of (i); the lower-map tie (`lowerMap_tie`, read) is a computation from the standard coordinates of the undefined forms, merged into new item (1)(c) |
| res:P7.S6.R15.Ledger | (4) integral coordinates at the base tuple (`exists_integralPendingObject_symmetricFormsLevel`, dom 79) | (5) still open | kept as new item (3) |
| res:P7.S6.R15.Ledger | (5) class-map properties of tied symmetric forms (`symmetric_level_clauses_hold`, dom 274) | (5) still open | kept as new item (4) |
| res:P7.S6.R15.Ledger | (6) coordinates for the twisted point maps (`lowerTieTwAt_all`, dom 69) | (5) still open | kept as new item (5) |
| res:P7.S6.R15.Ledger | (7) integral branching (`brOneIsBr`, `int_brOne`) | (4) real argument | new lemma res:P7.S6.R15.L7 (standard branching and raising maps defined; integrality via P5.S2.R28 (a), P5.S2.R21 (b)(i), P5.S2.R23 and a printed computation ξ^{(b)} = hw_σ); cited in the proof of (ii) for (C4) |
| res:P7.S6.R15.Ledger | (8) Fock duality of the two lattices (Du) (`pairBDual`, `nabDelDual`) | (4) real argument | new lemma res:P7.S6.R15.L6 (transported Weyl lattices defined; ⟨Δ(𝓛^∨),∇(𝓛)⟩ ⊆ O_K by local frames, transport and P5.S2.R23); L3 no longer assumes (Du) |
| res:P7.S6.R15.Ledger | (9) character data of the column input | (3) routine | conditions of the column input listed with pointers (`Formalism.L2.Col.Chars.Ok`, `Formalism.L2.Col.Primes.Ok`) in the proof; deduction of the roots of unity stays printed |
| res:P7.S6.R15.Ledger | (10) transport at constructed points (`view_at_built`, `baseSigns_of_bPt`) | (4) real argument | new lemma res:P7.S6.R15.L8 (sign law at constructed points from the explicit values; transport of the column view and real ties along the change of division data); proof of (vii) cites it |
| res:P7.S6.R15.Ledger | (11) shape of level characters; \|F_v\| = g_i | (1) written elsewhere | \|F_v\| = g_i cited from res:P14.S3.R02b.L1 at the place of use; the shape of the characters is part of the definition of the levels of the undefined tied forms and is recorded in new item (1)(b) |

## CHANGED OR ADDED RESULTS

res:P7.S6.R15.L6 — added: Fock duality (integrality direction) of transported Weyl and dual Weyl lattices over a number field; transported lattices from an O_E-lattice are lattices.
res:P7.S6.R15.L7 — added: definition of the standard branching map b_{λ,σ} and raising map ι_{λ,σ}; b_{λ,σ}(Δ_Z(λ)) ⊆ Δ_Z(σ) for interlacing λ, σ with σ_n = λ_N; shift invariance.
res:P7.S6.R15.L8 — added: transport of a property of column-data points to all constructed points in the slot of cores with columns (includes the sign law at constructed points).
res:P7.S6.R15.L3 — changed: the hypothesis (Du) is removed from the Claim (now proved by L6); the lattices Δ_c, ∇_c are defined through L6 (𝓛_{c,τ} = O_LL ε_τ(L^♯_c)).

## STILL OPEN

res:P7.S6.R15.Ledger — five statements about the point D(𝗐,Z) of column data, all about objects the paper names but does not define (tied symmetric column forms, Lean `Formalism.L2.Forms.ColsTiedSym` / `FormsTiedSym`, ~90 fields) or about records of the column input listed without unfolding in rem:P14.S2.R31b.ledger:
- (1) existence of standard tied symmetric column forms with period tie, level-character shape and lower-map tie; entry points `GlobalTheory.Mem.Col2.TC.colsTiedSym_std` (dom 417) and `GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie` (via `lowerMap_std`, ~10 declarations); used in (i), (iii), (iv), (v).
- (2) twisted period ties; `GlobalTheory.Mem.Col2.TC.colsTwPTiedS_std` (dom 281); used in (iv).
- (3) integral coordinate system at the base tuple; `GlobalTheory.RedPt0Pend.exists_integralPendingObject_symmetricFormsLevel` (dom 79); used in (i).
- (4) class-map properties (til injective, s_c bijective, Pt(Fi_m) ⊆ pt_C, norm bound); `Formalism.L2.GlobalTheoryTheory.Br.symmetric_level_clauses_hold` (dom 274); used in (i).
- (5) twisted point maps into pt_C, interlacing, coordinates (C1)-(C3) with standard branching maps; `GlobalTheory.PerQ.lowerTieTwAt_all` (dom 69); used in (ii).
Approximate total: 1,120 dominated declarations.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `P7_S6_b.tex`, res:P7.S6.R12.Ledger item (5) (transport for (c)): this transport, including the sign law at constructed points (`baseSigns_of_bPt`) and the induction of `view_at_built`, is now proved as res:P7.S6.R15.L8; the proof of P7.S6.R12 (c) can cite it instead of the Ledger item (a forward reference inside Part VII, Section 6).
- The file that introduces tied symmetric column forms (P14.S2.R30b / P14.S3.R02b in `P14_S2_i.tex` / `P14_S3_a.tex`, also P14.S4.W11 in `P14_S4_f.tex`, P6.S10.R09 in `P6_S10_a.tex`): the object `ColsTiedSym` is named but not defined anywhere in the paper; res:P7.S6.R15.Ledger (1)(a)-(c), (3), (4) list exactly the properties P7.S6.R15 uses; a definition giving at least these properties would allow these items to be closed.
- `P14_S4_f.tex`, the ledger of P14.S4.W05, W07-W11 ("P7.S6.R15 ... has not been read; that unit must print the six statements in the form used here"): P7.S6.R15 prints the six statements, (i)-(vi) and (vii), (viii); its proof is complete modulo res:P7.S6.R15.Ledger (1)-(5).
- `P5_S2_b.tex`, res:P5.S2.R28 (optional): Step 4 of res:P7.S6.R15.L7 shows that, when σ_n = λ_N, the raising map ι of P5.S2.R28 equals the explicit standard raising map, so br of P5.S2.R28 can be taken to be the standard branching map b_{λ,σ}.

## EDITORS' ITEMS

- Evidence §3, "for the editors to number and to re-run the order check": dismissed (labels fixed; new lemmas L6, L7, L8 placed before their first use inside the file).
- Referee F2 (move (vii), (viii) after P14.S2.R30d / P14.S4.O00a): dismissed for this file (cross-Part move); dependence stated in rem:P7.S6.R15.cmp (5), extended to L8.
- Referee F6 (add Σ e f = [E:Q] to Appendix A): dismissed as obsolete; \|F_v\| = g_i now cites res:P14.S3.R02b.L1.
- Referee F7 (make Ledger (8) readable): applied (L6).
- Referee F14 (notation proposals W6): dismissed (blueprint-only).
