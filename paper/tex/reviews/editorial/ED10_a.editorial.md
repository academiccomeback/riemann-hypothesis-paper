# Editorial pass ED10_a (2 Dec 2026): P10_S1, P10_S3_a, P10_S3_b, P10_S4_a, P10_S4_b, P10_S4_c, P10_S7_c, P10_S8_b, P10_S9

Files changed (each with an "EDITORIAL, 2 DEC 2026" section appended to its evidence file): `sections/P10_S3_a.tex`, `sections/P10_S4_c.tex`, `sections/P10_S7_c.tex`, `sections/P10_S8_b.tex`. Unchanged: `P10_S1`, `P10_S3_b`, `P10_S4_a`, `P10_S4_b`, `P10_S9`. Line ends were kept as LF (all nine files are LF).

Builds (`<key>_ed2`): `P10_S3_a_ed2`, `P10_S4_c_ed2`, `P10_S7_c_ed2`, `P10_S8_b_ed2` are OK, each with 0 undefined control sequences and 0 multiply defined labels; the only undefined references point to labels of other files, and every newly added `\cref` target (`res:A.9.29`, `res:A.9.7`, `res:A.10.14`, `res:A.10.15`, `res:A.10.16`, `res:A.12.11`, `res:A.12.12`, `res:A.12.13`) exists in a section file. The single "ERROR" line of the `P10_S8_b_ed2` build is the known pre-existing false positive (a box message beginning with "!" from the arrow in R14-area text, body line 446, not touched).

## APPENDIX A CITATIONS

### P10_S1
- List A is empty.

### P10_S3_a
- **res:A.9.29** (Mumford's fine moduli schemes A_{g,1,n}): **cited** in the proof of `res:P10.S3.R04.L2`.
  - Opening sentence of the proof: "the representability of the principal Siegel moduli problem (A.9.29)".
  - Step 2: replaces the bibliographic reference to Mumford--Fogarty--Kirwan, Ch. 7, Sec. 3 (the entry carries it); the name "Mumford's representability theorem" is kept.
  - `res:P10.S3.R04.L2.ledger`: "cited there as A.9.29".
  - Check: the entry (g >= 1, n >= 3, quasi-projective over Z[1/n] with universal triple, Weil-pairing morphism to Spec Z[zeta_n, 1/n], the dictionary principal polarisations <-> symmetric birigidified P with relatively ample Delta^*P and trivial kernel, and the fibre over zeta -> zeta_n^2 for n odd representing on Z[zeta_n,1/n]-schemes the triples of R04.L2 with d = 1) is exactly what Step 2 uses (h' >= 1, M >= 3 odd, all B_M-schemes).
  - The other place of use named in the brief, `res:P6.S4.R02a.L1`, is in P6_S4 and not in this job.
- **Item C** (slip reported by the writer of A.9): the proof cited "Zarhin's trick (res:A.9.7 (g))"; res:A.9.7 has parts (a)-(f), Zarhin's trick is (f). **Corrected** to (f), with the qualifier "A.9.7 (f) states it over a valuation ring; Step 1 carries it out over any base on which d is invertible" (A.9.7 (f) is the existence of a ppav direct-summand embedding over a valuation ring; Step 1 is the paper's own explicit construction over S, formalized by `GlobalTheory.UPel.HT.exists_zarhin_data_siegKerBy` and `GlobalTheory.ZarhinFam.exists_zarhin_object`, so the entry is cited for the idea, not as the input).

### P10_S3_b, P10_S4_a, P10_S4_b
- List A is empty.

### P10_S4_c
- **res:A.10.14** (higher derived limits over a small category): **cited** at both named places.
  - Proof of `res:P10.S4.R13.L1` (c): "Roos's theorem, A.10.14".
  - `res:P10.S4.R13.L1.rem` (2): (a) for H^j = lim^j over the category of elements, (b) for the exact left adjoint of restriction, enough injectives, and the three derived-functor properties used in (c); the references to Roos (1961), Grothendieck (Tohoku 1957) and Weibel (Ch. 2) were dropped, the entry carries them.
  - Hypothesis: the entry assumes I small relative to a fixed universe; Test_ell is not small in the ordinary sense, so the remark now says the entry is "applied relative to a universe in which Test_ell is small". This matches the formalization (`UpperTheory.Ru.crystallineComparison.TheoryEx`, read: `C : Type 1` with `Category.{0} C`, functors to `Type` and `ModuleCat.{0}`).

### P10_S7_c
- **res:A.10.15** (Fontaine's logarithm of Teichmueller representatives): **cited** at two places.
  - Proof of `res:P10.S7.R11.L2` (a): part (b) (b_x = log[u], phi(b_x) = ell b_x, g(b_x) = b_x + gamma t_B when g(x) = eps^gamma x); replaces the reference to Fontaine, Asterisque 223, Exp. II. `GlobalTheory.T.exists_teichmuller_log_unit_bcris` (src read) is exactly part (b).
  - Proof of `res:P10.S7.R11.L7`, Step 2: part (a), last identity (log[eps^{c(g)}] = c(g) t, c(g) in Z_ell), read in B_dR^+ through A_cris -> B_dR^+.
- **res:A.10.16** (Hodge bases of de Rham representations): **cited** at all three named places.
  - Proof of `res:P10.S7.R11.L2` (c): part (a), with the bound |p_j - q| <= N; replaces the reference to Fontaine, Asterisque 223, Exp. II. Normalisation agrees (xi = ev(E_p) generates ker theta, xi^q Q_ij = xi^{p_j} V_ij, rho(g) g(Q) = Q, jump counts dim_K gr^s D_dR).
  - Proof of `res:P10.S7.R11.L3`, Step 5: part (a) with the bound (L3 (b)'s filtration hypothesis is the hypothesis of the bound).
  - Proof of `res:P10.S7.R11.L6`: part (a) in Step 2; part (b) in Steps 3 and 5 (L-coefficients, embedding tau with sigma(tau(x)) = x, finite K'/K, counts dim_L gr^s D_dR(V)_tau = the Lean `multV`, sig of `GlobalTheory.HodgeAt.exists_hodge_at_embedding` read).

### P10_S8_b
- **res:A.12.11** (weak descent in every rank): **cited** in the proof of `res:P10.S8.R11`, Step 1, for "Alternative (W) always holds by the classical descent"; replaces the Labesse (2011, Sec. 5) reference, keeps the name and the remark on A.12.2 (b) ("A.12.11, which for 2 <= a <= 4 contains A.12.2 (b)"). Hypotheses and conclusion of the entry are those of the dichotomy and of (W) as printed. The text still says the formalization does not use the classical statement.
- **res:A.12.12** (cuspidal multiplicity one): **cited** in the proof of `res:P10.S8.R11`, Step 3 ("Shalika's theorem A.12.12"), replacing "Shalika 1974; cf. A.6.3 (c) and A.7.2 (a),(b)(i)". P_{e_0} and pi are cuspidal subspaces over the CM (totally complex) field E, equivalent as (g, K_infty)-GL_a(A_{E,f})-modules: the entry's hypothesis.
  - The other named places (`rem:P14.S8.R03.ledger`, `res:A.7.2`) are not in this job.
- **res:A.12.13** (Moeglin--Waldspurger): **cited** at two places.
  - Proof of `res:P10.S8.R11`, Step 2: "A.12.13 (b),(c)", replacing the 1989 reference. The sentence "the formalization proves this classification from scratch (ascComp)" overstated the Lean: `UpperTheory.BaseChangeIdentities.AscComp` (src read) states only (a) and (c), not the classification (b). The sentence now says only (c) is used, since the V_e of R10a come with the cuspidal representations they ascend from (`PositivityTheory.Rg.BcN.CsdAsc`, read), and that the formalization proves (c). "unique cuspidal P" became "normalised cuspidal P, unique up to isomorphism", as in (b).
  - Statement of `res:P10.S8.R10a`: the parenthetical on V_1, ..., V_c now begins "in the sense of A.12.13", for the notions "discrete" and "ascending from P via d" (not defined elsewhere in Part X). Lean: R10a uses `GlobalTheory.UnitaryBC.IsDiscrete` and `CsdAsc` (ascent `PositivityTheory.Rg.Rs.AscEmb`), the same declarations as `AscComp` (rhx show). Mathematics unchanged; listed under CHANGED RESULTS.
  - The place `res:A.12.2` is an Appendix A file, not in this job.

### P10_S9
- List A is empty.

Totals: 7 (file, entry) pairs in list A, all 7 cited.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P10_S1 | P14_S8 (pass 1) | row `hecke_l_adic_parameter_above_of_literature` / `TLIAlt.chP`: res:P14.S2.R05b (g) (A.4.8 (c) with law (one) of res:P10.S1.R02 (f)) | not for this file | The source (reviews/closure/P14_S8.closure.md, l. 70-74) shows this is a row update addressed to P16_S13_b (res:B.3); it reached P10_S1 only because it mentions res:P10.S1.R02. Law (one) is printed in R02 (f)(ii) as cited; nothing to change here. |
| P10_S1 | P12_S8_b (referee 2) | none (R02 now cited by L15, L17, L18) | already satisfied | No change asked. |
| P10_S3_b | P10_S3_c (pass 1) | no change needed; R11.L3 now cited by R09 (c), R12 (b),(c) | already satisfied | Checked: R11.L3 is cited in P10_S3_c at l. 82, 88 (proof of R09) and l. 161, 168, 172 (proof of R12). |
| P10_S4_a | P10_S4_c (pass 1) | no change needed; MH_a now defined in R13.L1 | already satisfied | MH_a is defined in `res:P10.S4.R13.L1` (P10_S4_c l. 45) and does not occur in P10_S4_a. |
| P10_S4_b | P10_S4_c (pass 1) | same | already satisfied | MH_a does not occur in P10_S4_b. |
| P10_S9 | P13_S4_g (pass 1) | whether (H4) of res:P13.S4.R47 follows from Theorem G (guard a = 1 or p > 16a^2) is unchecked | not for this file | The statement concerned is the hypothesis (H4) and the remark `res:P13.S4.R47.Ledger` in P13_S4_g; Theorem G as printed is Lean-faithful and needs no change. Analysis and Lean entry points under LEFT FOR THE CHIEF EDITOR. |
| P10_S9 | P13_S4_g (pass 2) | same, "remains unchecked" | not for this file | Same request. |

Totals: 7 requests; 0 applied, 4 already satisfied, 0 needs a writer, 3 not for this file.

## CHANGED RESULTS

res:P10.S8.R10a — citation only: "in the sense of res:A.12.13" added to the parenthetical on V_1, ..., V_c (definitions of "discrete" and "ascending"); mathematical content unchanged (Lean: `GlobalTheory.UnitaryBC.IsDiscrete`, `PositivityTheory.Rg.BcN.CsdAsc`, `PositivityTheory.Rg.Rs.AscEmb`).

## LEFT FOR THE CHIEF EDITOR

1. **(H4) of res:P13.S4.R47 and Theorem G** (requests from P13_S4_g to P10_S9). At the level of the printed statements, (H4) appears to follow from Theorem G as stated, by this argument (not checked against the Lean definitions):
   - (H4)(a) is Theorem G (1).
   - (H4)(b), case thr(w,a) = 1: (NcW) says y is tame, N_y = 0 and every eigenvalue z of y(gamma) satisfies z^{q_w - 1} = 1. Then rho(phi) rho(gamma) rho(phi)^{-1} = rho(gamma)^{q_w} = rho(gamma) for a Frobenius lift phi (rho(gamma) is diagonalisable with such eigenvalues), so rho(W_w), generated by rho(phi) and the cyclic rho(I_w) = <rho(gamma)>, is abelian: y is toral (res:P10.S1.R01 (ii) and its remark), and Theorem G (2)(b) gives x = y. The "unramified" clause is the special case of a toral y.
   - (H4)(b), case thr(w,a) = 2: w lies over a prime p splitting completely, so E_w = Q_p, the guard a = 1 or p > 16a^2 holds, and (NcW) is "tame, square-free, N_y = 0": Theorem G (2)(c).
   - (H4)(c): Theorem G (3)(a) (spherical) and (3)(b) (applied to the given sigma and rc, with the two cases as above).
   At the Lean level (H4) is `UpperTheory.GalS.CuspUAlt` (structure `UpperTheory.GalS.IsGalUAlt`), Theorem G is `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter : UpperTheory.GalStar.Row0b recT` (structure `UpperTheory.GalStar.PropsB`). To be compared: the polarisation predicates (`IsPolarized` in CuspUAlt, `GlobalTheory.ContraPair.PolarizedPair` in Row0b), the away-from-ell clause (`Aw (wdOf ...) (rc (algNorm sigma))` for every `IsRecT` map, against `UpperTheory.GalStar.AwayB`), and the above-ell clause (`UpperTheory.GalS.LocalConditionsAbovePrime` against `UpperTheory.GalStar.AboveB`). The formalization discharges (H4) by `UpperTheory.LiteratureTheorems.cusp_u_of_literature` = `UpperTheory.GalS.bridgeStar_alt` (Gelfand--Kazhdan dual) applied to `pair_u_of_literature`, which uses `field_of_starFull_alt` and the literature field `O.galoisRepOfPolarizedPairLit : UpperTheory.One.M.Row`. A writer of P13_S4_g could settle this and then replace "has not been checked here" in (H4) and in `res:P13.S4.R47.Ledger`.
2. **P16_S13_b (res:B.3)**: the row of `hecke_l_adic_parameter_above_of_literature` (P14_S8 request, misrouted to P10_S1) still has to be handled by the editor of P16_S13_b.
3. **A.9.7 (f) vs Step 1 of res:P10.S3.R04.L2**: the entry is Zarhin's trick over a valuation ring; Step 1 uses an explicit version over any base with d invertible and proves it. Cited with a qualifier; if the chief editor prefers, A.9.7 (f) could carry the general-base form, but nothing in this file depends on it.
4. **P10_S7_c, proof of R11.L6, Step 2** still cites "Fontaine, Asterisque 223, Exp. III" for "semistable implies de Rham"; this was not in list A and was left as it is.
5. **P10_S8_b, opening of the proof of R11**: "via the Gelfand--Kazhdan pairing and Speh-type classification of discrete conjugate-self-dual representations, pi is unitary" (formalized as `UpperTheory.V.Z.Tf.GOne.unitOf`) is not an application of A.12.13 as stated and was left uncited.
