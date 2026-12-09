# Evidence for P7_S7_c (unit P7.S7.R39)

## P7.S7.R39 — Smith normal form for an endomorphism over a PID  [Origin C | Mode cite | Ready C]

### Lean declarations read
- `Formalism.A.SmithData` (structure): PROOF-READ (all fields). It has bases `b`, `b'` indexed by `Fin d`, coefficients `a : Fin d → R`, and the relation `hy : ∀ i, y (b i) = a i • b' i`. There is no divisibility or non-vanishing field.
- `Formalism.A.nonempty_smith_normal_form`: PROOF-READ. Hypotheses: `CommRing R`, `IsDomain R`, `IsPrincipalIdealRing R` (so R is a PID), and M is free and finite, with `y : M →ₗ[R] M`. Conclusion: `Nonempty (SmithData y (finrank R M))`. Route: Mathlib `Submodule.smithNormalForm b0 (range y)` gives a basis bM of M, a basis bN of range y, an embedding f : Fin n ↪ Fin d and a with bN i = a i • bM (f i). Then Mathlib `Submodule.basisOfPid b0 (ker y)` gives a kernel basis. A section s of y on range y is built from chosen preimages, and the isomorphism ker y × range y ≃ M is (c,z) ↦ c + s z with inverse m ↦ (m − s(y m), y m). The basis is B = (bK.prod bN).map e, with ranks k + n = finrank, and it is reindexed by σ so that the lift of bN i sits at position f i, with the kernel vectors on the complement of range f and coefficients 0 there.
- `Formalism.A.SmithExists` (def): PROOF-READ. It is the same statement for R with `IsDomain` and `IsDiscreteValuationRing`, i.e. the DVR case.
- `Formalism.A.smith_form_exists`: PROOF-READ (`exact nonempty_smith_normal_form y`, because a DVR is a PID by instance).
- `Formalism.A.smithExists`: PROOF-READ (`:= smith_form_exists`).
- `Formalism.GM.SmithZp` (def): PROOF-READ. For every prime p, every n : ℕ (n = 0 allowed) and every M ∈ Mat_n(ℤ_p), there are U, V, d with IsUnit det U, IsUnit det V and M = U * diagonal d * V.
- `Formalism.GM.smith_form_p_adic_integers`: PROOF-READ. It applies `smithExists` to `Matrix.toLin' M` (column vectors) and reindexes through finrank = n. Q = std.toMatrix b has columns b_j, P = std.toMatrix b' has columns b'_j, and V = b.toMatrix std with QV = 1 and P·(b'.toMatrix std) = 1. Then MQ = P diag(a), and the conclusion is M = P diag(a) V. The printed proof of (ii) follows this step by step (U = P).
- `Formalism.GM.Top.smithZp`: PROOF-READ (`:= smith_form_p_adic_integers`).
- `Formalism.MainNotions.G.GramWindowAlt.gramWindow2_proved` (first Lean root): PROOF-READ at the level of its use of the result. It is the consumer ("Home"), not the statement of the unit: line 151 `choose U V d ... using fun j => Formalism.GM.Top.smithZp p n (M j)` factors the matrices M j over ℤ_p. The rest of its proof is outside this unit.
- Mathlib `Submodule.smithNormalForm`, `Basis.SmithNormalForm`, `Submodule.basisOfPid`: INFERRED. The Mathlib source is not available locally and is not in the index. The fields used (bM, bN, f with `.injective`, a, snf) match Mathlib's documented statement.

### Disagreements between the sketch and Lean
- The first Lean root (`gramWindow2_proved`) is the consumer, not the statement. The statement of the unit is `nonempty_smith_normal_form` (part (i), PID), with its DVR form `SmithExists` (the form actually called on the path) and `SmithZp` (part (ii)). This is recorded here, as rule W1 asks.
- The sketch writes $M_n(\mathbb Z_p)$ and $U,V\in GL_n(\mathbb Z_p)$. Lean asks for unit determinants (equivalent) and allows n = 0. The printed statement allows rank 0 too.
- Notation (rule W6 / C.1): the fixed letters a, b, d, n, i are not reused. Rank is ρ, bases are (e_l), (e'_l), coefficients are α_l, the PID is 𝒪, the matrix is Z, and the index is l.

### Comparison with the published theorem (origin C)
- The published elementary divisor theorem (stacked bases: Lang, *Algebra*, Ch. III, §7; matrix form e.g. Jacobson, *Basic Algebra I*, §3.7) is stronger than the form used: it adds α'_l ≠ 0 and the divisibility chain, and puts the vectors at the first ρ_1 positions. The form used drops these. The printed proof derives the form used from the published one in a few lines (section of y, splitting M = ker y ⊕ φ(y(M)), a kernel basis, the rank count).
- Different but equivalent route: the printed proof uses the published version with the inclusion {1..ρ_1} ⊆ {1..ρ}, where Lean uses Mathlib's version with an embedding f. With the inclusion, Lean's reindexing σ is the identity, so no reindexing step is printed.
- Freeness of ker y: Lean calls `Submodule.basisOfPid`. The printed proof cites the same theorem applied to the submodule K, since the stacked-bases form gives a basis of K.
- Editors: if the dropped divisibility and the derivation are judged a mismatch with the cited statement, the unit would become origin R, with the printed derivation as its reduction. It is kept as C here, as tagged. RefCheck is pending: the theorem numbers in Lang (Ch. III, Thm 7.8 and Thm 7.1) and Serre (*Local Fields*, Ch. II, §1) were written from memory and must be verified. They are printed at section level only.

### Results used that are not in the unit's deps
- None from the paper. Standard facts quoted by name: ℤ_p is a DVR (Serre, *Local Fields*, Ch. II); bases over a nonzero commutative ring have the same cardinality; a matrix with unit determinant is invertible (adjugate).
- False dependencies (rule W8): `P2.S4.R01a` (scale) and `P7.S1.R01` (prime classes) are not used by the statement or the proof. They probably come in through the consumer `gramWindow2_proved`. Only `A.3.4` is a real dependency.

### STATEMENT PASS (Ready C)
- `SmithData y d`: bases (e_l), (e'_l) of M indexed by {1..d}, α ∈ 𝒪^d, with y(e_l) = α_l e'_l.
- `IsDomain + IsPrincipalIdealRing`: principal ideal domain. `Module.Free + Module.Finite`: free of finite rank. `Module.finrank`: the rank ρ.
- `IsDiscreteValuationRing`: discrete valuation ring (the special case in the last sentence of (i)).
- `Matrix (Fin n) (Fin n) ℤ_[p]`: Mat_ρ(ℤ_p). `IsUnit U.det`: det U ∈ ℤ_p^×. `Matrix.diagonal d`: diag(α_1, …, α_ρ).
- No Lean identifier remains in the printed statement.

### Ledger entries
- None.

### Build
- `build_section.py`: OK, pages = 2, 0 undefined control sequences, 1 undefined reference (`res:A.3.4`, which is in another file, as expected), 0 overfull boxes.

## REVIEW RESPONSES
(Referee of P7_S7_c; review file reviews/P7_S7_c.review.md. These lines supersede the statements above that the printed proof follows `nonempty_smith_normal_form` and `smith_form_p_adic_integers` step by step, and the "Different but equivalent route" and "Freeness of ker y" items: the printed proof is now a citation, as W4 asks for origin C.)
- F1 (W4, density: archive's derivation of (i) from the stacked-bases form reproduced): fixed. The proof now cites the matrix Smith normal form (A.3.4; Jacobson, Basic Algebra I, §3.7), keeps only Z = U diag(α) V with U, V invertible, gets (ii) as the case 𝒪 = ℤ_p (plus the unit-determinant remark: det U det U⁻¹ = 1, and adjugate for the converse), and gets (i) by choosing a basis (v_s), e_l = Σ_s (V⁻¹)_{sl} v_s, e'_l = Σ_s U_{sl} v_s, coordinates of y(e_l) = l-th column of Z V⁻¹ = U diag(α). Re-checked against `SmithData` (hy) and `SmithZp` (statement unchanged). Origin C kept: the form used is the published conclusion with divisibility and ordering forgotten, read in bases (a citation, not a reduction). The archive's route (Mathlib stacked SNF + splitting via a section of y + kernel basis + reindexing σ; then (ii) from (i) via Q V = 1, M Q = P diag(a)) is recorded above and not printed.
- F2 (W6: x_l, ε_l reuse fixed letters of C.1; K, Φ reuse C.2 symbols): fixed; the shortened proof uses only v_l, e_l, e'_l, U, V, Z, α_l, l, s, c, w.
- F3 (W6: \mathcal O instead of the macro \cO): fixed (\cO throughout).
- F4 (W1/W7: `Formalism.A.smithExists`, the anchor of A.3.4, listed among the unit's own declarations): fixed; the Lean line now lists it separately as "anchor of the cited entry A.3.4 (stated there)".
- F5 (W4: no theorem numbers): partly fixed; printed "Jacobson, Basic Algebra I, §3.7, Theorem 3.8 (ref to verify)" and "Lang, Algebra, Ch. III, Theorem 7.8 (ref to verify)", following the practice of other sections. INFERRED (from memory, no library access): the numbers must be verified at RefCheck.
- Build after repair (name P7_S7_c): OK, 2 pages, 0 undefined control sequences, 1 undefined reference (res:A.3.4, Appendix A), 0 overfull boxes > 10pt.
