# ED14_b editorial report (2 Dec 2026)

Files: `P14_S2_f.tex`, `P14_S2_g.tex`, `P14_S2_h.tex`. All three were changed, built with 0 undefined control sequences and 0 multiply defined labels, and every `\cref` target in them exists in some section file. Each has a section "EDITORIAL, 2 DEC 2026" in its evidence file.

## APPENDIX A CITATIONS

**P14_S2_f**
- `res:A.4.14`: cited.
  - Proof of `res:P14.S2.R09.L9`. It now opens "This is A.4.14 (e) for the subfield ι(F)". The Steinitz step cites (b) instead of Bourbaki. Both uses in the proof (Galois conjugation fixing a transcendence basis, and z ↦ z+1) are instances of (b).
  - Proof of `res:P14.S2.R09.L11`, Step 3. The extension of the setup embedding to Frac O_e(v) cites (a): O_e(v) is finite over the level-k twist ring (Lean `exists_extend_fractionRing`, `NChoice.Oe_fin`). The choice of τ cites (c) for the countable field 𝕃 (Lean `TwConj.exists_aut_on` with `countable_alg`). The text also says that τ fixes 𝕃₀ because φ extends the setup embedding (`AtPlace.emb`).
- `res:A.4.45`: cited in the proof of `res:P14.S2.R09.L5`, in place of the Lang reference. The entry and the text use the same Lean declaration.

**P14_S2_g**
- `res:A.4.40`: cited in the proof of `res:P14.S2.R23.L13` (a), at places v ∤ T. Part (b) replaces the Jacobowitz reference, and (c) is cited for g_v L_v = M_v. The hypotheses hold: E_v/F_v is split or unramified, and L_v, M_v are self-dual.
  - Not cited at `res:P14.S2.R23.L18`. That proof spoke of "the standard classification of unimodular hermitian lattices", but the Lean (`LocCP.mkModel`, `agree_mk`) uses no lattice classification. The local model `Loc.Model` is just (local algebra data, splitting, measure). The phrase was corrected to say that the model is assembled from these components.
- `res:A.6.13`: cited in the proof of `res:P14.S2.R23.L16` (b) (Weil's homogeneous-space theorem), as (c) with two qualifications written into the text:
  1. (c) assumes ν finite on all compact sets. Here ν_v is known to be finite only on compact subsets of the open set of linearly independent tuples (`gramFibreMeasure_freeTuple_ne_zero_finite`), so (c) is applied to the action on that open set.
  2. (c) turns a stabiliser measure into a group measure, while the lemma needs the converse (Lean `weil_integration_formula_orbit`). The two directions agree after rescaling, by uniqueness of Haar measure.

**P14_S2_h**
- `res:A.4.26`: cited in the proof of `res:P14.S2.R28.L4` (a), which has the same statement and the same Lean declaration. The Serre and Neukirch references were dropped.
- `res:A.4.27`: cited in the proof of `res:P14.S2.R28.L4` (b), after the definition printed in (b) was corrected (see CHANGED RESULTS).
  - Before the correction, (b) defined the ray class field by "α, β ≡ 1 mod 𝔮", with no positivity condition. That is the wide ray class field, for which (i) fails (K₀ = ℚ, N = 3), and it differs from the entry's normalisation.
  - The entry, `res:P13.S4.R10a.L1` and the Lean `IsRay`/`RayPair` all use the narrow form: α ≡ β mod 𝔮, both prime to 𝔮, and αβ totally positive.
  - The brief also names `res:P14.S2.R28.L5` as a place of use, but L5 does not use ray class fields. They are used in the proof of `res:P14.S2.R28.L1`, which goes through L4 (b).
- `res:A.4.20`: cited as (c) in the proof of `res:P14.S2.R28.L5` (a), in place of "compare Serre". The consequence of (c) is (a) with c₁ = e₀², and the Lean declaration is the same.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S2_f | P11_S1 (p1) | η-equalities cite P11.S1.R06, R07(b) | already satisfied | L10 and ledger (c) cite both |
| P14_S2_f | P13_S2_b (p1) | definition unit for column datum (R30ba) | not for this file | P14_S2_i / P13 |
| P14_S2_f | P14_S2_e (p1) | unify state letter s / x | not for this file | cross-chunk notation decision (f writes a state as $\mathsf s$ throughout; e and h write $\mathsf x$) |
| P14_S2_f | P14_S2_h (p1) | Stage C = (S6), one open entry | applied | proved as L11. Ledger (e) no longer points to `rem:P14.S2.R30.ledger`; now "(S6) of R30.L2" |
| P14_S2_f | P14_S2_k (p1) | host hypotheses = P14.S4.R10ac.L2 | already satisfied | L2 proof cites it; ledger (a), (d) proved |
| P14_S2_f | P14_S2_l (p1) | one resolution for shared open items | obsolete | item (e) proved (L11) |
| P14_S2_f | P14_S2_e (p2) | unify state letter (carried) | not for this file | as above |
| P14_S2_f | P14_S2_h (p2) | L11 proves stageCExists; h may switch cref | already satisfied | switch made in h (see h, P14_S2_f p2) |
| P14_S2_g | P8_S2_a (p1) | R23.L5 Step 2 argument | already satisfied | Step 2 written out with R23.L12 |
| P14_S2_g | P8_S5_h (p1) | neatness Step 2 still in ledger (2) | already satisfied | as above; ledger item gone |
| P14_S2_g | P13_S2_b (p1) | definition unit for column datum | not for this file | |
| P14_S2_g | P6_S6_g (p2) | open Bessel non-vanishing now P6.S6.R43e.L15; cite, remove ledger | applied | Step (9) of L9 cites L15 via Step 5 of P6.S6.R43e.L4(d), with (GB) from (Gap) (`gapBigOfGapHyp`). The remark was kept, because its label is cited by P16_S15 and P14_S2_i; it is retitled "Source of the archimedean non-vanishing" and records the source |
| P14_S2_h | P11_S4_a (p1) | full unfolding of real/series/Galois side records | already satisfied | every field of `TwInputs.RealSide`, `SerSide`, `GalSideAlt` is named in the R28.L1 Conventions and the R28 statement (checked against the Lean `src`) |
| P14_S2_h | P11_S4_a (p1) | cite P11.S4.R10 (B) directly | already satisfied | R28 proof: "The export form (B) of … P11.S4.R10" |
| P14_S2_h | P13_S2_b (p1) | definition unit for column datum | not for this file | |
| P14_S2_h | P14_S2_f (p1) | (S6) same as f item (e) | obsolete | both proved |
| P14_S2_h | P14_S2_k (p1) | Green part = proof of P14.S2.R31d.L4 | already satisfied | (S1)(iv) cites R31d.L4 |
| P14_S2_h | P14_S2_k (p1) | (S2) cited by R31e, still open | obsolete | (S2) proved in R30.L2 |
| P14_S2_h | P14_S2_l (p1) | R30.L3 (b)–(d), (S4) now proved via R31i.* | already satisfied | R30.L3 cites R31i.L4, L5(c), L8; (S4) is R06. Duplicate R30 / R31i(ii) left to the chief editor |
| P14_S2_h | P14_S2_l (p1) | one resolution for shared open items | obsolete | (S2)–(S6) proved |
| P14_S2_h | P14_S2_m (p1) | no cite of R31l.L2/L3; readsCusp citable; HT cites R31l.L4/L7 | already satisfied | no R31l.L2/L3 cref; R28.L7 is the citable reading (P14_S2_m cites it); R28 (ii) cites R31l.L4 |
| P14_S2_h | P7_S8 (p2) | R08, R08.gc remain valid (R08.D1) | already satisfied | informational |
| P14_S2_h | P11_S4_a (p2) | record unfolding (carried) | already satisfied | as above |
| P14_S2_h | P11_S4_a (p2) | cite R10 (B) directly (carried) | already satisfied | as above |
| P14_S2_h | P14_S2_a (p2) | pinned frames paragraph; R05a.L5 Hecke point laws | applied | R28.L1 proof points to the paragraph before R05a.L4; R28.L2 proof cites R05a.L5 |
| P14_S2_h | P14_S2_c (p2) | ambIn_ok, ev_preX_frame, law0 citable | already satisfied | not used in h; twIdx_ok_closed stays shared (ledger (3) ↔ R03.L1.ledger) |
| P14_S2_h | P14_S2_f (p2) | cite R09.L11 for (S6) | applied | hypotheses compared |
| P14_S2_h | P14_S2_k (p2) | valsIn → R31d.L5; exists_realDat_keep in R31e.L10 | applied | (S0)(A): F6 → R31d.L5 (i); constructor → proof of R31e.L10; exAt_holds → item (3) of `rem:P14.S2.R31e.ledger` (item (1) of R14b.L1.ledger is now something else); ledger (1) rewritten |
| P14_S2_h | P14_S2_m (p2) | carried forward from p1 | already satisfied | as above |
| P14_S2_h | P14_S4_f (p2) | W11.ledger → O12.D1 | applied | ledger (2); "unopened" now qualifies the column-input records |

## CHANGED RESULTS

res:P14.S2.R28.L4 — in (b), the definition of a ray class field is corrected to the narrow form (α ≡ β mod 𝔮, prime to 𝔮, αβ totally positive; modulus 𝔮∞). This follows the Lean `GlobalTheory.FieldSize.IsRay` / `GlobalTheory.NT.RayPair` and `res:P13.S4.R10a.L1`. The proof of (b)(i) was adjusted to match (`absNorm_modEq_one`).

## LEFT FOR THE CHIEF EDITOR

1. **Appendix D (`P16_S15.tex`, table `tab:P16.S15.open`).** These rows list remarks that are no longer open:
   - `rem:P14.S2.R23.ledger`, now "Source of the archimedean non-vanishing", with no open item;
   - `res:P14.S2.R19.ledger` and `res:P14.S2.R09.ledger`, both titled "Sources…" and recording complete proofs.

   The counts in that appendix need regenerating. The `label_index.tsv` title of `rem:P14.S2.R23.ledger` changes from "Ledger" to the new title.
2. **`P14_S2_i.tex` line 382** cites `\cref{rem:P14.S2.R23.ledger}~(5)`. That remark has no item (5). The intended target is probably `rem:P14.S2.R23.statement` (5).
3. **State letter.** `P14_S2_f` writes a state as $\mathsf s$; `P14_S2_e` and `P14_S2_h` write $\mathsf x$. This needs a decision across the chunks.
4. **Duplicate theorem.** `res:P14.S2.R30` and `res:P14.S2.R31i` (ii) are the same Lean theorem, and each has a proof. Keeping one is a decision across files.
5. **`res:P14.S2.R28.L4` (b)(ii).** The proof sketch (and the proof of `res:A.4.27` (b)) does not mention total positivity. It carries through unchanged under the corrected definition. Optional: add a clause.
6. **`res:A.4.27`, note of the Appendix writer.** It is now consistent with `res:P14.S2.R28.L4`. The wide/narrow discrepancy was in the h statement and is now fixed.
