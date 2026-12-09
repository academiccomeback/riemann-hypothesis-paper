# Referee 2 report: P3_S4_b (check of the Pass-2 closing editor, 2 Dec 2026)

Scope: the single result changed by Pass 2, `res:P3.S4.R08a` (clauses (A8) and (A9)(a) rewritten), and the conversion of `res:P3.S4.R08a.ledger` into an ordinary remark. The result is a definition; no proof was added or rewritten. Build after repair: `P3_S4_b_ref2` OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 55 `\cref` targets are local or in `label_index.tsv`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P3.S4.R08a | `Formalism.BasicNotions.Extra` (exists; fields `lev : LevelData`, `th : ThetaX`, `th_io : th.TieIo`, `errX : ErrX`, `err : ErrDefs` unfolded completely) | WRONG | (1) (A8) dropped the clause that the error datum locates the places above the level primes (`ErrDefs.seen : SeenDef`, `ErrDefs.tauOf : TauOfDef`; present in the Pass-1 text); (2) (A9)(a) dropped signature-compatibility of `Xs`, `Ys` for j <= m (`Xs_sig`, `Ys_sig` : `SigOK`); (3) sp_{i,v} printed as an F_v-algebra isomorphism, Lean `splitG` is a ring isomorphism; (4) Iwahori condition printed for all x, Lean `Uloc_g` only for x in U_{J_0}(F_v); (5) condition at v \| T ("acting trivially on f_v((L*)_v)") ill-defined, Lean `UlocAlt` = `levelVL ⊓ stabFun`; (6) Bessel-period independence "when rk V_2 - rk V_1 odd" ignores the truncated subtraction of `Bper_odd` (only rk V_2 > rk V_1); (7) X_s(t,j) = X_j, Y_s(t,j) = Y_j printed without the range j <= m of `Xs_rec`, `Ys_rec`; (8) places of the error datum renamed v_T(u,v) instead of 𝔳_u(v) of R06 (E0), v with two meanings; (9) O_{E,v}, L_v, Stab, ⟨,⟩_{J_0} undefined; (10) y_c called a bijection though used as an element | all ten corrected in place (minimal wording; label, origin mark and `\Lean` line kept). Clauses (A1)-(A7) and (A9)(b)-(i), changed by Pass 1 and not by Pass 2, were not re-audited here. |

## PROOF REVIEW

No proof was added or rewritten by Pass 2. The two items of the former Ledger remark were "resolved" by kind (3) (definitional unfolding); the review of that unfolding against the Lean:

- Unit res:P3.S4.R08a (A8), severity blocker. The unfolding omitted a clause of `ErrDefs` (`seen`, `tauOf`): the error datum must locate the places above the level primes (R06 (E0)). Lean: `Formalism.BasicNotions.ErrDefs` (DataErr.lean 207-215), `SeenDef`, `TauOfDef` (62-70). Fix: clause restored.
- Unit res:P3.S4.R08a (A9)(a), severity blocker. `ThetaX.Xs_sig : ∀ t j, j ≤ m → (Xs t j).SigOK ∧ (Xs t j).IsDefinite`, `Ys_sig : ... (Ys t j).SigOK` (DataTheta.lean 628, 632); only "definite" was printed. Fix: "signature-compatible (R01a (a))" added for both families.
- Unit res:P3.S4.R08a (A8), severity major. `ColLevel.splitG : ... → E ⊗[F] F_v ≃+* F_v × F_v` (DataLevel.lean 119-120) is a ring isomorphism, not an F_v-algebra isomorphism. Fix: "ring isomorphism".
- Unit res:P3.S4.R08a (A8), severity major. `ColLevel.Uloc_g` (127-129) is "∀ x ∈ UPts ... (F_v), x ∈ Uloc v ↔ frG⁻¹ * bc(fst ∘ splitG) x * frG ∈ iwU"; the printed equivalence had no range for x. Fix: "for x ∈ U_{J_0}(F_v)", entrywise application stated.
- Unit res:P3.S4.R08a (A8), severity major. `ColLevel.UlocAlt : Uloc v = levelVL ... Lb ⊓ stabFun _ (fT v h)` (143) with `Formalism.UG.stabFun` (Statement.lean 453-476) = {g ∈ stabGL Λ : ∀ x ∈ Λ, f(gx) = f(x)}, Λ = (L*)_v. "Acting trivially on f_v((L*)_v)" has no meaning (no action on M_v). Fix: U_v = {g ∈ Stab(L_{♭,v}) ∩ U_{J_0}(F_v) : g(L*)_v = (L*)_v, f_v(gy) = f_v(y) ∀ y}.
- Unit res:P3.S4.R08a (A9)(a), severity major. `ThetaX.Bper_odd : ∀ A B ι p, Odd (B.rank - A.rank) → ...` (663), ℕ-subtraction. Fix: "when rk V_2 > rk V_1 and rk V_2 - rk V_1 is odd".
- Unit res:P3.S4.R08a (A9)(a), severity major. `ThetaX.Xs_rec`, `Ys_rec : ∀ j, j ≤ m → Xs t j = X j` (642-643). Fix: "X_s(t,j) = X_j and Y_s(t,j) = Y_j for j <= m"; maps X_s → Y_s E-linear for all j, isometric for j < m (`iXYs`, `iXYs_isom`).
- Unit res:P3.S4.R08a (A8), severity minor. Notation of the error datum (𝔳_u(v') of R06 (E0)); O_{E,v} (`intV` = `tensInt`), L_v (`latS`), Stab (`stabGL`), ⟨x,y⟩_{J_0} = x̄ᵀJ_0y (`hform`) defined in place; y_c as elements with the double-coset bijection (`y`, `y_bij`); "compact open" written as the conditions `U_compact`, `U_open`.
- Unit res:P3.S4.R08a.ledger (remark), severity minor. "(A7), (A8) in R16" was false (R16 takes F = 0 from R03 (S10), not from (A7)) and the list was incomplete. Fix: the cross-references in this section listed correctly ((A1)-(A4) in R09, (A9) in R09a, (A6) in R14, (A1) in R15, (A8) in R16, (A5) in R16a); "now" removed.

Checked exact against the Lean: lattice conditions (`Lb_int`, `Lb_dual`, `Lb_index`, with f = 2n from `Ranks.f`); `Uloc_le`, `Uloc_lev`, `Uloc_hyp`; I^+_v = `iwU` (`congPre` of the upper unitriangular group, = I^+_v of res:P6.S2.R08 (ii)); `fM_card`, `fT_ne`, `fT_T`, `fT_L`; `U_eq`; `w1`; `y_lat`; `stabI`, `stabI_inj`, `stabI_range`, `stabI_lat`; `PiGLevel`, `PiTLevel` as reprinted; every other field of `ThetaX` and the tie `TieIo` (`carY`, `petY`, `dnY`; ∂_{μ,j} = `Rows.Data.io`; C_u = `Rows.Data.Mu`; e_j 1-indexed = Lean `e (j-1)`). The `\Lean` names added by Pass 2 (`ColLevel`, `PiGLevel`, `PiTLevel`, `iwU`, `levelVL`, `stabFun`, `ThetaX.TieIo`, `petY`, `dnY`, `carY`, `TH.SPar`) all exist. No `\LeanRef` was added by Pass 2.

## LEDGER REMARKS

None remain in `P3_S4_b.tex` (Grep "Ledger": 0). After the repairs above, (A8) states the full `ColLevel` record and both level conditions, and (A9)(a) states the full `ThetaX` record and its tie `TieIo`; the two items of the former Ledger remark are therefore resolved on the page, and its conversion to the ordinary remark "Completeness of the compatibility bundle" (label kept) stands.

## CHANGED BY THE REFEREE

res:P3.S4.R08a

## REQUESTS TO OTHER FILES

- `P6_S2.tex`, res:P6.S2.R08 (ii) (for its editor; not changed here): the hermitian form ⟨y,y'⟩ = ȳᵀJ_0y' is introduced only in the proof; R08a (A8) now defines ⟨x,y⟩_{J_0} itself, so nothing is required, but a definition in the statement of R08 (ii) would make the reference "the notation of res:P6.S2.R08 (ii)" cover it.
- Appendix D (`P16_S15.tex`) and `P14_S2_i.tex`: the Pass-2 request stands (res:P3.S4.R08a.ledger is no longer a Ledger remark; Part III has no Ledger remark in this file).
