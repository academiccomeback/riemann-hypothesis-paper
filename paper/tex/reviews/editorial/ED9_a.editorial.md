# Editorial pass ED9_a (2 Dec 2026)

Files: P9_S1_a, P9_S1_b, P9_S1_c, P9_S3_a, P9_S4_b, P9_S6_a, P9_S6_c, P9_S6_d, P9_S7_a, P9_S7_b.
Changed: P9_S1_a, P9_S1_b, P9_S1_c, P9_S4_b, P9_S6_c, P9_S6_d, P9_S7_a, P9_S7_b (each with an "EDITORIAL, 2 DEC 2026" section in its evidence file). Unchanged: P9_S3_a, P9_S6_a.
Builds (`<key>_ed2`): all eight changed files compile with 0 undefined control sequences and 0 multiply defined labels; every new `\cref` points to a label that exists in a section file.
All edits are in proofs, remarks or the paragraph between a `\Lean` line and a proof. No printed statement of a result was changed. Labels, origin marks, `\Lean` lines and the order of results are kept, and so are line ends (CRLF or LF, as before).

## APPENDIX A CITATIONS

**P9_S1_a**
- `res:A.9.15`: **cited**, (a) three times in the proof of `res:P9.S1.R14.L1`: in the first sentence, where the Shafarevich and Griffiths--Harris references were dropped; at the Jacobian criterion and the holomorphic implicit function theorem; and at "regular, hence factorial (Auslander--Buchsbaum)". (c) is cited at "by generic smoothness" in the proof of `res:P9.S1.R14.L2`. The hypotheses hold: the charts are affine of finite type over C with regular local rings of dimension e and an SNC boundary, and A is a finitely generated Q-domain of transcendence degree e. Part (b), density, is not used in this file; it is used in P9_S9_c.

**P9_S1_b**
- `res:A.9.24`: **cited**, (b) in the proof of `res:P9.S1.R16`, in two places: the first sentence, where the Fulton reference was replaced and the names Snapper and Kleiman and `res:A.9.2`(e) were kept; and the rational-section recursion (ii). `res:P9.S1.R17` has its own proof and does not use (c).

**P9_S1_c**
- `res:A.1.11`: **cited**, (a), (b), (c) and (e) in the opening paragraph of the proof of `res:P9.S1.R23.L5`, and (c), (e) at Sard in part (b) of that proof. (d) and (e) are cited in Step 1 of the proof of `res:P9.S1.R23.L2` (change of variables, applied chart by chart on {Psi_0 != 0}).
- `res:A.9.16`: **cited**, (b) in the integrality step of `res:P9.S1.R23.L6`(a). A parenthesis was added: X' is integral and proper over Z with function field Frac(B_W).
- `res:A.9.17`: **cited**:
  - (a) at the primitive element theorem in `res:P9.S1.R23.L4`;
  - (b) and (c) in `res:P9.S1.R23.L6`(a), replacing the Atiyah--Macdonald and Matsumura references. A clause states that the function-field extension is finite, which is the hypothesis of (c);
  - (d) in Step 3 of `res:P9.S1.R23.L6`(b);
  - (f) at the isolated-points step in `res:P9.S1.R23.L5`(a).
- `res:A.9.24`: **cited**, (a) and (b) in the proof of `res:P9.S1.R23.L7`(a), replacing the Fulton reference. The projection onto the blocks kappa(K) is a morphism, because the block map is onto those blocks. It maps V' onto V and pulls O(a) back to O(kappa_! a).

**P9_S3_a**
- `res:A.9.25`: **not cited, not used in this file.** `res:P9.S3.R05` only defines formHeight, which the entry quotes. Neither its statement nor its proof uses the identification of [K:Q] formHeight with the Fubini--Study height; that identification is used in `res:P9.S9.R10a.L5` (P9_S9_c). A forward pointer in R05 would also be imprecise: the entry's last assertion needs the compatibility of A_sigma with a conjugation-compatible B_sigma and a Chow form of a point, which R05 does not impose.

**P9_S4_b**
- `res:A.9.27`: **cited**, (a) and (b) in Step 3 of the proof of `res:P9.S4.R12.L5`. This replaces the Mumford and Faltings--Chai references and the note "an Appendix A entry in this form is requested for this unit". The identification of the dlog class with d(phi_L)(v_b) now says "up to a sign fixed by the convention for transition functions", as in the entry; the basis statement does not depend on the sign. (a) over W = Spec K is also cited in the uniqueness argument of `res:P9.S4.R12.L2`(i). The hypotheses hold: affine base, a frame that is a basis of Lie, and L_PP rigidified, relatively ample, with K(L) = 0.
- `res:A.9.30`: **not cited**, at the proofs of `res:P9.S4.R13` and `res:P9.S4.R09` and at `rem:P9.S4.R13.ledger`(a). The difference is this:
  - The entry's clause (iii) gives, for each cone sigma, a real linear form l_sigma with phi <= l_sigma on C(X) and equality exactly on sigma.
  - The paper's "smooth strict phi-cone" (definitions paragraph of P9_S4_b; Lean `GlobalTheory.PolFan.IsStrict`) requires some N_0 >= 1 and l in Hom_Z(Bal_O(X), Z) with l(gamma_i) = N_0 phi(gamma_i), N_0 phi <= l on the integral diagonal-non-negative forms, and equality only on the cone.
  - So the paper needs a supporting form that is rational, integral after multiplying by N_0. The entry does not assert this, and it does not follow formally from a real l_sigma, since there are infinitely many constraints near the boundary of C(X).
  - All other clauses match the Lean: smoothness (`IsCone.basis`), no self-intersections (`NoEquivRays`), positive homogeneity, superadditivity, integer and positive values, faces, cover, finitely many orbits.
  - Lean read: `exists_invariant_smoothProjFan_noSelfIntersections` (sig); `PolFan.IsPolFan`, `IsPolFanOn`, `IsCone`, `IsStrict`, `NoSelfInt`, `NoEquivRays` (src).

**P9_S6_c**
- `res:A.1.10`: **cited**, in the Gaussian lattice-sum step of the proof of `res:P9.S6.R09.L6`, replacing the Stein--Weiss reference. The inequality is exactly the one used, with B^T B = Y/2 and Lambda* = B^{-T} Z^g.
- `res:A.3.9`: **cited** at the same place, as "stated also as". It is the same inequality; see LEFT FOR THE CHIEF EDITOR.
- `res:A.9.18`: **cited**:
  - (a) in the proof of `res:P9.S6.R09.L7`(ii), the intersection of DVR overrings, replacing the Bourbaki reference;
  - (b) in the proof of `res:P9.S6.R11.L7`, testing at height-one primes, replacing the Bourbaki reference;
  - (a) again at "A_q is a discrete valuation ring" in the same proof.
  - Part (c), the Gauss valuation, is not used in this file.

**P9_S6_d**
- `res:A.1.11`: **cited**, (b) at the constant rank theorem in Step (6) of the proof of `res:P9.S6.R12.L3`.
- `res:A.4.40`: **cited**, (c), (d) and (e) in Step 2(c) of the proof of `res:P9.S6.R13`; the Jacobowitz reference is reduced to the name. Part (e) is included because the formalization's self-duality is for the alternating trace form EFf(xi, G): see `GlobalTheory.selfDual_lattices_one_genus` (hypothesis `hdual`) and `SheetDecomposition.StdModel`, both read with src.
- `res:A.4.41`: **cited** in Step (3) of the proof of `res:P9.S6.R13.L1`. The text keeps generation by Eichler transformations attached to a hyperbolic pair, which is what the formalization proves (`PositivityTheory.EqVol.divisible`, src). The entry supplies the classical form the argument needs: generation by unipotent elements, which have n-th roots.
- `res:A.6.17`: **cited**:
  - (b) at Borel--Harish-Chandra in `res:P9.S6.R12a.L8`(i);
  - (b) in Step 3 of the proof of `res:P9.S6.R13`, replacing the Annals reference;
  - (a) at Hua's realisation in Step 1 of `res:P9.S6.R13`, replacing the Hua reference. The invariant density det(1 - Z*Z)^{-(p+q)} matches rho_ball.

**P9_S7_a**
- `res:A.9.28`: **cited**, (c) in Step 7 of the proof of `res:P9.S7.R06.L8`, next to `res:A.9.7`(d); the Mumford reference was dropped. It is also cited in the paragraph before that proof, at "complex theta uniformisation of polarised abelian varieties". Lean `ThetaUnifAV` was read with show: its form Ef is bijective, so the polarisation is principal, as in (c).

**P9_S7_b**
- `res:A.4.40`: **cited**, (e) in the proof of `res:P9.S7.R08.L1`(a), with the Jacobowitz reference reduced to the name, and in `res:P9.S7.R08.ledger`. The hypotheses hold: unimodular O_E-adjoint alternating forms of the same rank, and E/E^+ unramified at all finite places (PEL host).

Totals: 18 (file, entry) pairs, of which 16 are cited and 2 are not (A.9.25 in P9_S3_a, A.9.30 in P9_S4_b).

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P9_S6_a | P9_S6_d (pass 1) | Riemann lattice defined locally in P9_S6_d before R12.L1; could move to P9_S6_a | already satisfied | "Nothing required" (the requester's words). The definition stands in P9_S6_d; moving it is optional and would move content between files. |
| P9_S6_a | P9_S7_a (pass 1) | optional forward pointer from root origin (R01(c)) to the Hodge tie R06.D1(b) | obsolete (optional, declined) | No change of content was asked for. A Hodge tie is not literally a root origin without its fixed datum: its system is indexed by Psi x {0..N-1} with no "none", it has delta_M = n deg(Fl) instead of [F:Q] deg(Fl), and its own clauses (i)-(iii) differ. A one-line pointer would need qualification. R06.D1 already refers back to R01 ("Keep the notation of..."). |
| P9_S6_a | P14_S2_a (pass 1) | frame point, integral frame, Hecke kernel, section of weight defined in P14_S2_a; Part IX may cite them | not for this file | None of these terms occurs in P9_S6_a (checked by grep); the uses are in P9_S8_* (not in this job). |
| P9_S6_a | P14_S2_a (pass 2) | same, carried forward | not for this file | As above. |
| P9_S6_c | P9_S7_d (referee 2) | R11.L10--L13 duplicate R15.L7 (keep one copy); paragraph (b) before R15.L2 omits "over F_{c0} in C" and "P a period map" | not for this file | The wording is in P9_S7_d.tex (R15.L2 lives there). Keeping one copy is a structural decision for the chief editor, and this job may not delete. P9_S6_c R11.L10 itself states the framed-point notion fully. |
| P9_S7_b | P9_S7_a (pass 1) | add res:P9.S7.R06.L6, D1, L7, L8 and two equation labels to label_index.tsv | not for this file | This concerns the label index. The labels exist in P9_S7_a.tex, and P9_S7_b's references to D1, L7 and L8 resolve. |

Totals: 6 requests; 0 applied, 2 already satisfied or obsolete, 0 needing a writer, 4 not for this file.

## CHANGED RESULTS

none

(The remark `res:P9.S7.R08.ledger` gained a citation `\cref{res:A.4.40}` (e); its content is unchanged. No statement of a lemma, proposition or theorem was touched.)

## LEFT FOR THE CHIEF EDITOR

1. **`res:A.9.30`, a possible amendment.** Clause (iii) could add that l_sigma can be taken rational, with N_sigma l_sigma in Hom(B(X), Z) for some N_sigma >= 1, as the paper's smooth strict phi-cone and Lean `PolFan.IsStrict` require. If the classical sources (Faltings--Chai Ch. IV-V; AMRT Ch. IV) give this, the entry can then be cited at:
   - the proof of `res:P9.S4.R13` (first sentence, "classical; rem:P9.S4.R13.ledger (a)");
   - the proof of `res:P9.S4.R09` ("classical, rem:P9.S4.R13.ledger (a)");
   - `rem:P9.S4.R13.ledger`(a).
2. **`res:A.1.10` and `res:A.3.9` are duplicates.** Both state the same Poisson inequality, with the same Lean `GaussPoissonBound`. P9_S6_c now cites both ("A.1.10, stated also as A.3.9"). If one is withdrawn, drop it from the proof of `res:P9.S6.R09.L6`.
3. **`res:A.9.25`** is not used in P9_S3_a; its use is `res:P9.S9.R10a.L5` (P9_S9_c, job of another editor).
4. **Requests for other files:**
   - P9_S7_d: the wording of paragraph (b) before `res:P9.S7.R15.L2` (add "over the inclusion F_{c0} in C" and "P a period map", as in `IsFlatGen.mem`).
   - The duplicate chain `res:P9.S6.R11.L10`--`L13` (P9_S6_c) versus `res:P9.S7.R15.L7` (P9_S7_d).
   - label_index.tsv: the P9_S7_a labels listed above.
   - P9_S8_*: may cite the P14_S2_a paragraphs on frame points, integral frames, Hecke kernels and sections.
5. **Observed slip, not in this job's lists and not changed.** In Step 2(b) of the proof of `res:P9.S6.R13` (P9_S6_d), G and G' are called "skew-Hermitian Gram matrices".
   - In the Lean, G is Hermitian, with `cc (G a b) = G b a`. The PEL form is the trace form `EFf (-xi) G` with conj(xi) = -xi, so the skew-Hermitian matrix is xi G (`SheetDecomposition.StdModel`, `SheetDecomposition.ArithIdx`, read with src).
   - Step 2(c) then applies `res:P9.S6.R13.L1` with J = G, which requires J^T = c(J), that is Hermitian G.
   - Suggested minimal fix: "Hermitian Gram matrices G, G' (the alternating forms being the trace forms of xi G, xi G' for a fixed xi with conj(xi) = -xi)", to be checked by the file's writer.
